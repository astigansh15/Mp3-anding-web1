import cairo, sys, os, random, math
from PIL import Image
from engine import *
import scenes_hitemup as S
OUT = sys.argv[1]
GOLD, OLIVE = THEME['gold'], THEME['red']

def silhouette(ctx, P, O, x, y, h, action='stand', facing='front', rim=GOLD):
    sw, sh = int(h * 1.3), int(h * 1.3)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, sw, sh)
    c2 = cairo.Context(surf)
    draw_person(c2, P, O, sw / 2, sh - 10, h, facing, 1.3, action, 'neutral')
    ox, oy = x - sw / 2, y - (sh - 10)
    for r, a in ((16, 0.25), (8, 0.5), (4, 0.9)):
        for k in range(12):
            ang = k * 2 * PI / 12
            ctx.save(); ctx.translate(ox + math.cos(ang) * r, oy + math.sin(ang) * r)
            col(ctx, rim, a / 6); ctx.mask_surface(surf, 0, 0); ctx.restore()
    g = cairo.LinearGradient(0, oy, 0, oy + sh)
    g.add_color_stop_rgb(0, 0.10, 0.09, 0.06); g.add_color_stop_rgb(1, 0.02, 0.02, 0.02)
    ctx.save(); ctx.set_source(g); ctx.mask_surface(surf, ox, oy); ctx.restore()
    u = h / 100
    if O.get('chain'):
        sh_y = y - 80 * u
        ctx.move_to(x - 4.6 * u, sh_y - 2 * u)
        ctx.curve_to(x - 5 * u, sh_y + 9 * u, x + 5 * u, sh_y + 9 * u, x + 4.6 * u, sh_y - 2 * u)
        ctx.set_line_width(1.1 * u); col(ctx, '#f2c14e' if O['chain'] == 'gold' else '#d9dde3'); ctx.stroke()

# Tupac 1996 likeness: slim athletic build, bald head under a front-tied paisley bandana, chain, baggy jeans
TUP_S = (S.TUPAC, S.O_(shirt='#fff', pants='#111', shoes='#111', chain='gold', hat=('bandana_front', '#111'), fit='baggy'), 'power', 'front')
def store(ctx, w, h):
    vgrad(ctx, 0, 0, w, h * 0.62, [(0, '#3b2a20'), (1, '#5a4030')])
    rng = random.Random(4)
    for r in range(int(h * 0.55 / 140)):
        for c in range(int(w / 128) + 1):
            x, y = 30 + c * 128, 40 + r * 140
            fill_rrect(ctx, x, y, 116, 116, 4, rng.choice(['#d62828', '#1d3557', '#f2c14e', '#2a9d8f', '#6a4c93', '#ff7a1a', '#e9e9e9']))
            fill_ellipse(ctx, x + 58, y + 58, 30, 30, '#111', 0.6)
    vgrad(ctx, 0, h * 0.62, w, h * 0.38, [(0, '#6b5040'), (1, '#3a2a20')])

def bursts(ctx, cx, cy, R, n=24):
    for k in range(n):
        a = 0.2 + k * 2 * PI / n
        ctx.move_to(cx, cy)
        ctx.line_to(cx + math.cos(a - 0.06) * R, cy + math.sin(a - 0.06) * R)
        ctx.line_to(cx + math.cos(a + 0.06) * R, cy + math.sin(a + 0.06) * R)
        ctx.close_path(); col(ctx, GOLD if k % 2 else OLIVE, 0.2); ctx.fill()

def hook(ctx, cx, cy, s):
    w, h = 940 * s, 270 * s
    fill_rrect(ctx, cx - w / 2, cy - h / 2, w, h, 30 * s, '#0b0d08', 0.93)
    rrect(ctx, cx - w / 2, cy - h / 2, w, h, 30 * s); ctx.set_line_width(6 * s); col(ctx, GOLD); ctx.stroke()
    text(ctx, "TUPAC'S MOST SAVAGE DISS", cx, cy - 72 * s, 50 * s, '#ffffff', outline='#000', ow=5 * s)
    text(ctx, 'CAME FROM A', cx, cy, 52 * s, GOLD, outline='#000', ow=5 * s)
    text(ctx, '1984 LOVE SONG', cx, cy + 72 * s, 56 * s, '#ff4d6d', outline='#000', ow=5 * s)

def badge(ctx, x, y, s):
    star(ctx, x, y, 96 * s, 72 * s, 16, 0.2, OLIVE); star(ctx, x, y, 84 * s, 64 * s, 16, -0.2, GOLD)
    fill_ellipse(ctx, x, y, 62 * s, 62 * s, '#0b0d08'); text(ctx, 'TRIVIA', x, y, 31 * s, GOLD)

def frame_border(ctx, w, h):
    m = 22
    ctx.save(); ctx.rectangle(0, 0, w, h); rrect(ctx, 78, 78, w - 156, h - 156, 26)
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); col(ctx, '#0b0d08'); ctx.fill(); ctx.restore()
    for off, lw, c in ((-8, 7, GOLD), (50, 5, OLIVE), (56, 2.5, GOLD)):
        rrect(ctx, m + off, m + off, w - 2 * (m + off), h - 2 * (m + off), 34 - off * 0.4); ctx.set_line_width(lw); col(ctx, c); ctx.stroke()
    marquee(ctx, w, h, 44, 30, 0.0)
    for cx_, cy_ in ((44, 44), (w - 44, 44), (44, h - 44), (w - 44, h - 44)):
        star(ctx, cx_, cy_, 30, 13, 8, 0.3, GOLD); fill_ellipse(ctx, cx_, cy_, 11, 11, OLIVE)

def sparkles(ctx, w, h, n, seed):
    rng = random.Random(seed)
    for i in range(n):
        sparkle(ctx, rng.uniform(60, w - 60), rng.uniform(60, h - 60), rng.uniform(8, 22), '#fff3b0', rng.uniform(0.6, 1))

def title(ctx, x, y, w):
    fill_rrect(ctx, x - w / 2, y - 55, w, 110, 55, '#0b0d08'); rrect(ctx, x - w / 2, y - 55, w, 110, 55)
    ctx.set_line_width(5); col(ctx, GOLD); ctx.stroke(); text(ctx, 'FANS MISS THIS', x, y, 58, GOLD)

def vertical():
    w, h = 1080, 1920
    s_ = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); ctx = cairo.Context(s_)
    store(ctx, w, h); bursts(ctx, 540, 1300, 1200); radial_glow(ctx, 540, 1300, 520, GOLD, 0.3)
    S.vinyl(ctx, 830, 1050, 150, 0.4, label='#ff4d6d', spin=0, text1="DON'T LOOK", text2='ANY FURTHER')
    P, O, a, f = TUP_S; silhouette(ctx, P, O, 400, 1800, 920, a, f)
    hook(ctx, 540, 500, 1.0); title(ctx, 560, 195, 560); badge(ctx, 175, 200, 0.85)
    fill_rrect(ctx, 650, 1240, 360, 64, 32, OLIVE); text(ctx, 'DENNIS EDWARDS • 1984', 830, 1272, 26, '#ffffff')
    sparkles(ctx, w, h, 40, 3); frame_border(ctx, w, h); return s_

def horizontal():
    w, h = 1920, 1080; k = 2
    s_ = cairo.ImageSurface(cairo.FORMAT_RGB24, w * k, h * k); ctx = cairo.Context(s_); ctx.scale(k, k)
    store(ctx, w, h); bursts(ctx, 1400, 640, 1300, 28); radial_glow(ctx, 1400, 640, 520, GOLD, 0.3)
    S.vinyl(ctx, 1640, 560, 170, 0.4, label='#ff4d6d', spin=0, text1="DON'T LOOK", text2='ANY FURTHER')
    P, O, a, f = TUP_S; silhouette(ctx, P, O, 1250, 1040, 920, a, f)
    hook(ctx, 600, 520, 1.0); title(ctx, 420, 195, 560); badge(ctx, 800, 195, 0.85)
    fill_rrect(ctx, 1460, 770, 360, 64, 32, OLIVE); text(ctx, 'DENNIS EDWARDS • 1984', 1640, 802, 26, '#ffffff')
    sparkles(ctx, w, h, 55, 9); frame_border(ctx, w, h); return s_

for name, fn in (('vertical_1080x1920', vertical), ('horizontal_3840x2160', horizontal)):
    s_ = fn(); png = os.path.join(OUT, f'tmp_{name}.png'); s_.write_to_png(png)
    Image.open(png).convert('RGB').save(os.path.join(OUT, f'gangstashorts_hitemup_thumbnail_{name}.jpg'), quality=95, subsampling=0)
    os.remove(png)
print('ok')
