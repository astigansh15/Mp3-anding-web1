"""Free fallback beat generator: an ORIGINAL boom-bap instrumental synthesized from scratch (no samples, no vocals).
Used when ElevenLabs Music credits run out.
usage: python3 beatmaker.py <out.wav> <seconds> <mood: nostalgic|tense|triumphant|playful> [bpm] [seed]
"""
import sys, wave
import numpy as np

OUT, DUR, MOOD = sys.argv[1], float(sys.argv[2]), sys.argv[3]
BPM = float(sys.argv[4]) if len(sys.argv) > 4 else {'nostalgic': 86, 'tense': 88, 'triumphant': 92, 'playful': 94}[MOOD]
rng = np.random.default_rng(int(sys.argv[5]) if len(sys.argv) > 5 else 7)
SR = 48000
N = int(DUR * SR)
t = np.arange(N) / SR
L = np.zeros(N)
R = np.zeros(N)
beat = 60 / BPM
bar = 4 * beat


def add(sig, start, gain=1.0, pan=0.0):
    i = int(start * SR)
    if i >= N:
        return
    j = min(N, i + len(sig))
    L[i:j] += sig[:j - i] * gain * (1 - max(0, pan))
    R[i:j] += sig[:j - i] * gain * (1 + min(0, pan))


def env(n, a=0.002, d=0.2):
    x = np.arange(n) / SR
    return np.minimum(1, x / a) * np.exp(-x / d)


def kick():
    n = int(0.45 * SR)
    x = np.arange(n) / SR
    f = 50 + 90 * np.exp(-x * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 0.18) + 0.15 * np.tanh(rng.standard_normal(n) * env(n, 0.0005, 0.004))


def snare():
    n = int(0.35 * SR)
    noise = rng.standard_normal(n)
    noise = np.convolve(noise, np.ones(3) / 3, 'same')
    x = np.arange(n) / SR
    tone = np.sin(2 * np.pi * 185 * x) * env(n, 0.001, 0.05)
    return (0.75 * noise * env(n, 0.001, 0.09) + 0.5 * tone)


def hat(open_=False):
    n = int((0.18 if open_ else 0.05) * SR)
    noise = rng.standard_normal(n)
    noise = noise - np.convolve(noise, np.ones(8) / 8, 'same')
    return noise * env(n, 0.0005, 0.06 if open_ else 0.012)


def keys(freqs, length, bright=1.0):
    n = int(length * SR)
    x = np.arange(n) / SR
    s = np.zeros(n)
    for f in freqs:
        for h, a in ((1, 1.0), (2, 0.45 * bright), (3, 0.18 * bright), (4, 0.08 * bright)):
            s += a * np.sin(2 * np.pi * f * h * x * (1 + 0.0007 * h))
    return s * env(n, 0.004, 0.9) / len(freqs)


def strings(freqs, length):
    n = int(length * SR)
    x = np.arange(n) / SR
    s = np.zeros(n)
    for f in freqs:
        for dt in (-0.004, 0, 0.004):
            ph = 2 * np.pi * f * (1 + dt) * x
            s += (2 * ((ph / (2 * np.pi)) % 1) - 1)
    s = np.convolve(s, np.ones(24) / 24, 'same')
    a = np.minimum(1, x / 0.35) * np.minimum(1, (length - x) / 0.4)
    return s * a / (3 * len(freqs))


def bass(f, length):
    n = int(length * SR)
    x = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * x) + 0.3 * np.sin(4 * np.pi * f * x)) * env(n, 0.005, 0.5)


def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


# minor progressions per mood (MIDI roots)
PROG = {'nostalgic': [57, 53, 55, 52], 'tense': [50, 50, 51, 49], 'triumphant': [57, 55, 53, 55], 'playful': [57, 60, 55, 53]}[MOOD]
bars = int(DUR / bar) + 1
swing = beat * 0.08
for b in range(bars):
    t0 = 2.0 + b * bar          # 2 s crackle intro
    if t0 >= DUR - 2.5:
        break
    root = PROG[b % 4]
    chord = [hz(root + 12), hz(root + 15), hz(root + 19)]
    # drums: boom-bap pattern
    add(kick(), t0, 0.9)
    add(kick(), t0 + 1.5 * beat + swing, 0.6)
    add(kick(), t0 + 2.5 * beat + swing, 0.75)
    add(snare(), t0 + beat, 0.55, 0.05)
    add(snare(), t0 + 3 * beat, 0.55, 0.05)
    for k in range(8):
        add(hat(k == 7), t0 + k * beat / 2 + (swing if k % 2 else 0), 0.16 if k % 2 else 0.22, -0.3)
    # dusty piano stabs
    add(keys(chord, beat * 1.4, 0.8), t0, 0.22, 0.2)
    add(keys(chord, beat * 0.9, 0.8), t0 + 2.5 * beat + swing, 0.17, 0.2)
    # bass
    add(bass(hz(root - 12), beat * 1.8), t0, 0.38)
    add(bass(hz(root - 12), beat * 1.2), t0 + 2.5 * beat + swing, 0.3)
    # kung-fu string swell every other bar
    if b % 2 == 1 or MOOD in ('tense', 'triumphant'):
        add(strings([hz(root + 24), hz(root + 27)], bar * 0.95), t0, 0.10 if MOOD != 'triumphant' else 0.14, -0.2)
mix = np.stack([L, R], 1)
# vinyl crackle + low hiss throughout
crackle = (rng.random((N, 1)) > 0.9993) * rng.standard_normal((N, 1)) * 0.25
mix += crackle + rng.standard_normal((N, 2)) * 0.004
# tape-ish lowpass + soft saturation
k = np.ones(5) / 5
mix = np.stack([np.convolve(mix[:, c], k, 'same') for c in (0, 1)], 1)
mix = np.tanh(mix * 1.4) / 1.4
fade = np.ones(N)
fi, fo = int(0.8 * SR), int(3 * SR)
fade[:fi] = np.linspace(0, 1, fi)
fade[-fo:] = np.linspace(1, 0, fo)
mix *= fade[:, None]
mix /= max(1e-6, np.abs(mix).max()) / 0.89
w = wave.open(OUT, 'wb')
w.setnchannels(2)
w.setsampwidth(2)
w.setframerate(SR)
w.writeframes((mix * 32767).astype(np.int16).tobytes())
w.close()
print('ok', OUT, f'{DUR:.1f}s', f'{BPM:.0f} BPM', MOOD)
