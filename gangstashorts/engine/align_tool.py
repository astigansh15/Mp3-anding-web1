"""usage: python3 align_tool.py <dir> <keep_pause_s> <tempo>  -> narration.wav, words.json"""
import numpy as np, wave, json, re, difflib, sys, subprocess, os
D, keep, tempo = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
os.chdir(D)
W = json.load(open('transcript_raw.json'))
w = wave.open('raw_narration.wav'); sr = w.getframerate(); n = w.getnframes()
a = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32)
win = int(sr * 0.02); env = np.array([np.abs(a[i:i + win]).max() for i in range(0, len(a), win)])
quiet = env < 32768 * 10 ** (-40 / 20)
segs = []; start = 0; j = 0
while j < len(quiet):
    if quiet[j]:
        k = j
        while k < len(quiet) and quiet[k]: k += 1
        if (k - j) * win / sr > keep:
            cs = j * win + int(sr * keep / 2); ce = k * win - int(sr * keep / 2)
            if j == 0: cs = 0; ce = max(0, k * win - int(sr * 0.15))
            if k >= len(quiet): ce = len(a); cs = j * win + int(sr * 0.6)
            segs.append((start, cs)); start = ce
        j = k
    else: j += 1
segs.append((start, len(a)))
b = np.concatenate([a[s:e] for s, e in segs if e > s])
o = wave.open('trim.wav', 'wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes(b.astype(np.int16).tobytes()); o.close()
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'trim.wav', '-af', f'atempo={tempo},aresample=48000,loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', 'narration.wav'], check=True)
def mp(ms):
    s_ = ms / 1000 * sr; acc = 0
    for st, en in segs:
        if s_ < st: return acc / sr / tempo
        if s_ <= en: return (acc + s_ - st) / sr / tempo
        acc += en - st
    return acc / sr / tempo
script = open('script.txt').read().split()
norm = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
tw = [norm(x[0]) for x in W]; sw = [norm(x) for x in script]
times = [None] * len(script)
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, sw, tw, autojunk=False).get_opcodes():
    if tag == 'equal':
        for k in range(i2 - i1): times[i1 + k] = (mp(W[j1 + k][1]), mp(W[j1 + k][2]))
    elif j2 > j1:
        s0 = mp(W[j1][1]); e0 = mp(W[j2 - 1][2]); nn = i2 - i1
        for k in range(nn): times[i1 + k] = (s0 + (e0 - s0) * k / nn, s0 + (e0 - s0) * (k + 1) / nn)
        print('fix', script[i1:i2], '<-', [W[x][0] for x in range(j1, j2)])
for i, t in enumerate(times):
    if t is None:
        ps, pe = times[i - 1]; m = (ps + pe) / 2; times[i - 1] = (ps, m); times[i] = (m, pe)
json.dump([{"w": s, "s": round(x, 3), "e": round(y, 3)} for s, (x, y) in zip(script, times)], open('words.json', 'w'))
print('duration', len(b) / sr / tempo)
for i, (s, (x, y)) in enumerate(zip(script, times)):
    print(i, s, round(x, 2), end=' | ')
