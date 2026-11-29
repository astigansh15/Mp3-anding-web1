"""Original synthesized sound effects (no samples, no copyright) + mixer.

usage: python3 sfx.py <project_dir> <in.wav> <cues.json> <out.wav>
cues.json: [[time_s, "type", gain_db], ...]   gain_db optional (default per type)
Types: rewind, whoosh, siren, crowd, cheer, flash, scratch, gavel, phone, boom, bang, typewriter, cash,
       heartbeat, impact, riser, ding, paper, door, plane, crickets, tape_stop, beep
The mix is re-normalized to -14 LUFS / -1.5 dBTP (two-pass loudnorm).
"""
import sys, os, json, subprocess, wave
import numpy as np

SR = 48000
rng = np.random.default_rng(7)


def env(n, a=0.01, r=0.2):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    if na: e[:na] = np.linspace(0, 1, na)
    if nr: e[-nr:] *= np.linspace(1, 0, nr)
    return e


def noise(d):
    return rng.standard_normal(int(d * SR))


def lp(x, k):
    # simple one-pole low-pass, k in (0,1): higher = brighter
    y = np.empty_like(x); acc = 0.0
    for i in range(len(x)):
        acc += k * (x[i] - acc); y[i] = acc
    return y


def bp_sweep(d, f0, f1, q=0.05):
    """noise through a moving resonant band (cheap: ring-modulated low-passed noise)."""
    n = int(d * SR); t = np.arange(n) / SR
    f = np.geomspace(f0, f1, n)
    ph = 2 * np.pi * np.cumsum(f) / SR
    base = lp(noise(d), q)
    return base * np.sin(ph) * 6


def tone(d, f, kind='sine'):
    t = np.arange(int(d * SR)) / SR
    if kind == 'sine': return np.sin(2 * np.pi * f * t)
    if kind == 'saw': return 2 * ((f * t) % 1) - 1
    if kind == 'square': return np.sign(np.sin(2 * np.pi * f * t))


def chirp(d, f0, f1, kind='saw'):
    n = int(d * SR)
    f = np.geomspace(f0, f1, n)
    ph = np.cumsum(f) / SR
    if kind == 'sine': return np.sin(2 * np.pi * ph)
    return 2 * (ph % 1) - 1


def norm(x, peak=0.9):
    m = np.max(np.abs(x)) or 1
    return x / m * peak


def make(kind):
    if kind == 'rewind':
        # tape rewind: fast warbling pitch rising squeal + chattering noise + tape stop click
        d = 1.1
        n = int(d * SR); t = np.arange(n) / SR
        f = 300 * np.exp(np.linspace(0, 2.2, n)) * (1 + 0.08 * np.sin(2 * np.pi * 23 * t))
        sq = np.sin(2 * np.pi * np.cumsum(f) / SR)
        chat = lp(noise(d), 0.3) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 38 * t)))
        x = 0.55 * sq + 0.45 * chat
        x *= env(n, 0.05, 0.08)
        click = np.zeros(n); click[-int(0.02 * SR):] = rng.standard_normal(int(0.02 * SR)) * np.linspace(1, 0, int(0.02 * SR))
        return norm(x + click)
    if kind == 'tape_stop':
        d = 0.7; n = int(d * SR)
        f = np.linspace(220, 20, n)
        return norm(chirp(d, 220, 25, 'saw') * env(n, 0.005, 0.2))
    if kind == 'whoosh':
        d = 0.6; n = int(d * SR)
        x = bp_sweep(d, 300, 3000, 0.08)
        e = np.sin(np.linspace(0, np.pi, n)) ** 2
        return norm(x * e)
    if kind == 'riser':
        d = 1.4; n = int(d * SR)
        x = bp_sweep(d, 200, 5000, 0.1) + 0.3 * chirp(d, 120, 900, 'sine')
        return norm(x * np.linspace(0, 1, n) ** 2 * env(n, 0.01, 0.05))
    if kind == 'siren':
        d = 2.4; n = int(d * SR); t = np.arange(n) / SR
        f = 700 + 400 * np.sign(np.sin(2 * np.pi * 1.6 * t))  # hi-lo
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * np.sin(4 * np.pi * np.cumsum(f) / SR)
        return norm(x * env(n, 0.15, 0.6))
    if kind in ('crowd', 'cheer'):
        d = 2.5 if kind == 'crowd' else 1.8; n = int(d * SR)
        x = lp(noise(d), 0.25) + 0.5 * lp(noise(d), 0.6)
        mod = 0.6 + 0.4 * lp(np.abs(noise(d)), 0.0008) * 6
        if kind == 'cheer':
            x += 0.15 * sum(np.sin(2 * np.pi * (f + 30 * np.sin(np.arange(n) / SR * 5 + f)) * np.arange(n) / SR)
                            for f in (420, 510, 640, 760))
        return norm(x * np.clip(mod, 0, 1.5) * env(n, 0.3, 0.8))
    if kind == 'flash':
        d = 0.45; n = int(d * SR)
        x = np.zeros(n)
        k = int(0.012 * SR); x[:k] = rng.standard_normal(k) * np.linspace(1, 0, k)
        whine = chirp(0.4, 2000, 6000, 'sine') * np.linspace(0.3, 0, int(0.4 * SR))
        x[int(0.05 * SR):int(0.05 * SR) + len(whine)] += whine[:n - int(0.05 * SR)]
        return norm(x)
    if kind == 'scratch':
        d = 0.5; n = int(d * SR); t = np.arange(n) / SR
        rate = np.sin(2 * np.pi * 3 * t) * 900 + 1000
        x = lp(noise(d), 0.5) * np.sin(2 * np.pi * np.cumsum(np.abs(rate)) / SR)
        return norm(x * env(n, 0.01, 0.1))
    if kind == 'gavel':
        x = np.zeros(int(0.9 * SR))
        for st in (0.0, 0.32):
            d = 0.25; n = int(d * SR)
            hit = (np.sin(2 * np.pi * 180 * np.arange(n) / SR) + 0.6 * np.sin(2 * np.pi * 410 * np.arange(n) / SR)
                   + 0.5 * lp(noise(d), 0.7)) * np.exp(-np.arange(n) / SR * 28)
            i = int(st * SR); x[i:i + n] += hit
        return norm(x)
    if kind == 'phone':
        x = np.zeros(int(2.0 * SR))
        for st in (0.0, 1.0):
            d = 0.6; n = int(d * SR); t = np.arange(n) / SR
            r = (np.sin(2 * np.pi * 440 * t) + np.sin(2 * np.pi * 480 * t)) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 20 * t)))
            i = int(st * SR); x[i:i + n] += r * env(n, 0.01, 0.05)
        return norm(x)
    if kind == 'boom':
        d = 1.6; n = int(d * SR); t = np.arange(n) / SR
        crack = rng.standard_normal(n) * np.exp(-t * 35)
        body = np.sin(2 * np.pi * (55 + 60 * np.exp(-t * 12)) * t) * np.exp(-t * 3.5)
        tail = lp(noise(d), 0.05) * np.exp(-t * 2.5) * 3
        return norm(0.6 * crack + body + tail)
    if kind == 'bang':
        d = 0.5; n = int(d * SR); t = np.arange(n) / SR
        x = rng.standard_normal(n) * np.exp(-t * 40) + 0.5 * lp(noise(d), 0.1) * np.exp(-t * 8) * 4
        return norm(x)
    if kind == 'typewriter':
        x = np.zeros(int(1.4 * SR))
        for k in range(11):
            i = int((k * 0.11 + rng.uniform(0, 0.03)) * SR); n = int(0.03 * SR)
            x[i:i + n] += rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 180)
        i = int(1.25 * SR); n = int(0.12 * SR)
        x[i:i + n] += np.sin(2 * np.pi * 1800 * np.arange(n) / SR) * np.exp(-np.arange(n) / SR * 25)
        return norm(x)
    if kind == 'cash':
        x = np.zeros(int(1.0 * SR))
        n = int(0.05 * SR); x[:n] += rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 90)
        n2 = int(0.9 * SR); t = np.arange(n2) / SR
        bell = (np.sin(2 * np.pi * 2600 * t) + 0.6 * np.sin(2 * np.pi * 3900 * t)) * np.exp(-t * 6)
        x[int(0.08 * SR):int(0.08 * SR) + n2] += bell[:len(x) - int(0.08 * SR)]
        return norm(x)
    if kind == 'heartbeat':
        x = np.zeros(int(1.6 * SR))
        for st in (0.0, 0.22, 0.8, 1.02):
            d = 0.15; n = int(d * SR); t = np.arange(n) / SR
            i = int(st * SR); x[i:i + n] += np.sin(2 * np.pi * 55 * t) * np.exp(-t * 30)
        return norm(x)
    if kind == 'impact':
        d = 1.2; n = int(d * SR); t = np.arange(n) / SR
        x = np.sin(2 * np.pi * (45 + 40 * np.exp(-t * 15)) * t) * np.exp(-t * 3) + 0.4 * rng.standard_normal(n) * np.exp(-t * 25)
        return norm(x)
    if kind == 'ding':
        d = 1.0; t = np.arange(int(d * SR)) / SR
        return norm((np.sin(2 * np.pi * 1320 * t) + 0.4 * np.sin(2 * np.pi * 2640 * t)) * np.exp(-t * 4))
    if kind == 'paper':
        d = 0.5; n = int(d * SR)
        return norm(lp(noise(d), 0.6) * (0.4 + 0.6 * np.abs(np.sin(np.arange(n) / SR * 40))) * env(n, 0.02, 0.2))
    if kind == 'door':
        d = 0.6; n = int(d * SR); t = np.arange(n) / SR
        return norm(np.sin(2 * np.pi * 90 * t) * np.exp(-t * 12) + 0.4 * lp(noise(d), 0.2) * np.exp(-t * 10) * 3)
    if kind == 'plane':
        d = 3.0; n = int(d * SR)
        return norm((lp(noise(d), 0.05) * 4 + 0.2 * tone(d, 120, 'saw')) * np.sin(np.linspace(0, np.pi, n)))
    if kind == 'beep':
        d = 0.5; return norm(tone(d, 1000) * env(int(d * SR), 0.005, 0.01))
    raise ValueError(kind)


DEFAULT_DB = dict(rewind=-15, tape_stop=-17, whoosh=-20, riser=-20, siren=-21, crowd=-21, cheer=-20, flash=-17, scratch=-17,
                  gavel=-14, phone=-19, boom=-12, bang=-14, typewriter=-18, cash=-17, heartbeat=-15, impact=-14, ding=-19,
                  paper=-20, door=-17, plane=-21, beep=-22)


def read(fn):
    out = subprocess.run(['ffmpeg', '-v', 'error', '-i', fn, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(out, np.float32).reshape(-1, 2).copy()


if __name__ == '__main__':
    D, IN, CUES, OUT = sys.argv[1:5]
    os.chdir(D)
    mix = read(IN)
    cues = json.load(open(CUES))
    cache = {}
    for c in cues:
        t, kind = c[0], c[1]
        db = c[2] if len(c) > 2 else DEFAULT_DB[kind]
        if kind not in cache:
            cache[kind] = make(kind).astype(np.float32)
        x = cache[kind] * (10 ** (db / 20))
        i = int(t * SR)
        j = min(len(mix), i + len(x))
        if i >= len(mix):
            continue
        mix[i:j, 0] += x[:j - i]
        mix[i:j, 1] += x[:j - i]
    tmp = '_sfx_premix.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', tmp],
                   input=mix.astype(np.float32).tobytes(), check=True)
    p1 = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', tmp, '-af',
                         'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = json.loads(p1[p1.rfind('{'):p1.rfind('}') + 1])
    ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', ln + ',aresample=48000', '-ar', '48000', OUT], check=True)
    os.remove(tmp)
    print('ok', OUT, len(cues), 'cues')
