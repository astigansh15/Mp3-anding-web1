"""Shared helpers for batch-2 scene modules."""
import random
from engine import *
from scenes_missy import chip, O_
from scenes_firstrap import vinyl45


def crowd_backs(ctx, t, seed, y0=1720, rows=2, n=6, h=480, acts=('cheer', 'clap'), fit='baggy'):
    rng = random.Random(seed)
    for row in range(rows):
        for i in range(n):
            P, O = crowd_person(rng)
            O['fit'] = fit
            draw_person(ctx, P, O, 200 + i * 140 + row * 70, y0 + row * 150, h, 'back', t, acts[(i + row) % len(acts)],
                        'happy', phase=i + row * 0.5, upper_only=True)


def spots(ctx, xs, y, w, t, c='#fff3c4', a=0.14):
    for x in xs:
        ctx.move_to(x, 230)
        ctx.line_to(x - w, y)
        ctx.line_to(x + w, y)
        ctx.close_path()
        col(ctx, c, a + 0.04 * math.sin(t * 3 + x))
        ctx.fill()


def turntables(ctx, x, y, t, w=420):
    fill_rrect(ctx, x - w / 2, y, w, 90, 10, '#2b2b2b')
    for k in (-1, 1):
        cx_ = x + k * w * 0.27
        vinyl45(ctx, cx_, y + 30, 52, t * (1.4 if k < 0 else 1.0), label='#e63946' if k < 0 else '#ffb703', txt='')
        line(ctx, cx_ + 50, y - 10, cx_ + 20, y + 20, 4, '#bbb')
    fill_rrect(ctx, x - 26, y + 10, 52, 60, 6, '#111')
    for k in range(3):
        fill_ellipse(ctx, x - 12 + k * 12, y + 30, 4, 4, '#3ae0ff' if int(t * 4 + k) % 2 else '#155')


def speaker_stack(ctx, x, y, t, h=420):
    for r in range(int(h // 140)):
        fill_rrect(ctx, x - 70, y - (r + 1) * 140, 140, 136, 8, '#1a1a1a')
        pr = 42 + 5 * abs(math.sin(t * 9 + r))
        fill_ellipse(ctx, x, y - r * 140 - 68, pr, pr, '#333')
        fill_ellipse(ctx, x, y - r * 140 - 68, 12, 12, '#111')


def outro_lines(ctx, t, gold, red):
    lines = [('Stay tuned to', '#ffffff', 58), ('gangstashorts', gold, 92), ('for more Hip Hop', '#ffffff', 58),
             ("legends' stories!", red, 62)]
    for k, (s, c, sz) in enumerate(lines):
        pp = ease_out_back(clamp((t - 0.1 - k * 0.15) / 0.45))
        ctx.save()
        ctx.translate(540, 440 + k * 95)
        ctx.scale(pp, pp)
        text(ctx, s, 0, 0, sz, c, outline='#000000', ow=7, shadow=True)
        ctx.restore()


# ---- standard uniforms (rule: proper attire; police always with cap, duty belt + holster, badge, radio)
def police_uniform(color='#1d3557', tag='POLICE', **kw):
    return O_(shirt=color, pants=color, shoes='#111', hat=('police', color), tag=tag, collar=True, sleeves='long',
              acc=('duty_belt', 'badge'), **kw)


def fbi_agent(**kw):
    return O_(shirt='#f1faee', jacket='#1b263b', pants='#2b2d42', shoes='#111', collar=True, acc=('fbi',), tag='FBI', **kw)


def judge_robe(tag='JUDGE'):
    return O_(shirt='#f1faee', jacket='#0b0b0b', pants='#0b0b0b', shoes='#111', tag=tag, collar=True, sleeves='long')
