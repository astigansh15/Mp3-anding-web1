import sys, random
from engine import *
import scenes_hitemup as S
import thumb_cinematic as T
OUT = sys.argv[1]

def record_wall(ctx, x, y, w, h, s):
    rng = random.Random(4)
    for r in range(2):
        for c in range(6):
            bx = x + w * 0.58 + c * 70 * s
            by = y + h * 0.33 + r * 80 * s
            if bx < x + w - 40 * s:
                fill_rrect(ctx, bx, by, 64 * s, 64 * s, 3 * s, rng.choice(['#5a1a12', '#3a2a12', '#4a3a1a', '#2a1a2a']), 0.85)
                fill_ellipse(ctx, bx + 32 * s, by + 32 * s, 18 * s, 18 * s, '#0a0604', 0.7)

def held_record(c2, fx, fy, h):
    u = h / 100
    S.vinyl(c2, fx + 22 * u, fy - 112 * u, 13 * u, 0.4, label='#ff4d6d', spin=0)

cfg = dict(prefix='gangstashorts_hitemup', header='FANS MISS THIS', name='TUPAC.', tagline="HIT 'EM UP • 1996",
           neon='RECORDS', chain='TUPAC', facing='front',
           person=(S.TUPAC, S.O_(shirt='#f5f5f5', jacket='#151515', pants='#2f4a72', shoes='#fff', chain='gold',
                                 hat=('bandana_front', '#111'), tex={'jacket': 'leather', 'pants': 'denim'}, fit='baggy'), 'cheer_one'),
           prop=held_record, scene=record_wall)
T.render(cfg, OUT)
print('ok')
