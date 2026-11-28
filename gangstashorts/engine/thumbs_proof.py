import cairo, sys, os, random, math
from PIL import Image
from engine import *
import scenes_proof as S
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

# Proof: heavier build, beard, fitted cap tilted, gold chain. Eminem: slimmer, buzz cut, hoodie, mic.
PROOF_S = (S.PROOF, S.O_(shirt='#fff', jacket='#111', pants='#111', shoes='#111', hat=('cap_tilt', '#111'), chain='gold', fit='baggy'), 'power', 'r')
EM_S = (S.EMINEM, S.O_(shirt='#fff', pants='#111', shoes='#111', sleeves='long', tex={'shirt': 'hoodie'}, hood=True, chain='silver', fit='baggy'), 'mic', 'l')

def lunchroom(ctx, w, h):
    vgrad(ctx, 0, 0, w, h * 0.62, [(0, '#c9c2a6'), (1, '#a8a089')])
    for row in range(int(h * 0.62 / 56) + 1):
        off = 60 if row % 2 else 0
        for k in range(-1, int(w / 120) + 2):
            rrect(ctx, k * 120 + off, row * 56, 116, 52, 4); col(ctx, '#d8d1b6'); ctx.fill()
    vgrad(ctx, 0, h * 0.62, w, h * 0.38, [(0, '#8c8c80'), (1, '#5b5b52')])
    fill_rrect(ctx, 30, h * 0.6, w - 60, 46, 10, '#b5651d')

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
    text(ctx, "EMINEM'S BEST FRIEND", cx, cy - 72 * s, 52 * s, '#ffffff', outline='#000', ow=5 * s)
    text(ctx, 'SNUCK HIM INTO SCHOOL', cx, cy, 58 * s, GOLD, outline='#000', ow=5 * s)
    text(ctx, 'TO BATTLE RAP', cx, cy + 72 * s, 52 * s, '#ffffff', outline='#000', ow=5 * s)

def badge(ctx, x, y, s):
    star(ctx, x, y, 96 * s, 72 * s, 16, 0.2, OLIVE); star(ctx, x, y, 84 * s, 64 * s, 16, -0.2, GOLD)
    fill_ellipse(ctx, x, y, 62 * s, 62 * s, '#0b0d08'); text(ctx, 'TRIVIA', x, y, 31 * s, GOLD)

def frame_border(ctx, w, h):
    m = 22
    ctx.save(); ctx.rectangle(0, 0, w, h); rrect(ctx, m + 18, m + 18, w - 2 * (m + 18), h - 2 * (m + 18), 26)
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); col(ctx, '#0b0d08'); ctx.fill(); ctx.restore()
    for off, lw, c in ((0, 10, GOLD), (14, 5, OLIVE), (24, 2.5, GOLD)):
        rrect(ctx, m + off, m + off, w - 2 * (m + off), h - 2 * (m + off), 34 - off * 0.4); ctx.set_line_width(lw); col(ctx, c); ctx.stroke()
    for cx_, cy_ in ((m + 6, m + 6), (w - m - 6, m + 6), (m + 6, h - m - 6), (w - m - 6, h - m - 6)):
        star(ctx, cx_, cy_, 30, 13, 8, 0.3, GOLD); fill_ellipse(ctx, cx_, cy_, 11, 11, OLIVE)

def sparkles(ctx, w, h, n, seed):
    rng = random.Random(seed)
    for i in range(n):
        sparkle(ctx, rng.uniform(60, w - 60), rng.uniform(60, h - 60), rng.uniform(8, 22), '#fff3b0', rng.uniform(0.6, 1))

def title(ctx, x, y, w):
    fill_rrect(ctx, x - w / 2, y - 55, w, 110, 55, '#0b0d08'); rrect(ctx, x - w / 2, y - 55, w, 110, 55)
    ctx.set_line_width(5); col(ctx, GOLD); ctx.stroke(); text(ctx, 'DID YOU KNOW?', x, y, 60, GOLD)

def vertical():
    w, h = 1080, 1920
    s_ = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); ctx = cairo.Context(s_)
    lunchroom(ctx, w, h); bursts(ctx, 540, 1300, 1200); radial_glow(ctx, 540, 1300, 520, GOLD, 0.3)
    P, O, a, f = PROOF_S; silhouette(ctx, P, O, 330, 1800, 860, a, f)
    P, O, a, f = EM_S; silhouette(ctx, P, O, 760, 1800, 800, a, f)
    hook(ctx, 540, 480, 1.0); title(ctx, 540, 165, 600); badge(ctx, 128, 166, 0.95)
    fill_rrect(ctx, 340, 690, 400, 70, 35, OLIVE); text(ctx, 'DETROIT', 540, 725, 40, '#ffffff')
    sparkles(ctx, w, h, 40, 3); frame_border(ctx, w, h); return s_

def horizontal():
    w, h = 1920, 1080; k = 2
    s_ = cairo.ImageSurface(cairo.FORMAT_RGB24, w * k, h * k); ctx = cairo.Context(s_); ctx.scale(k, k)
    lunchroom(ctx, w, h); bursts(ctx, 1400, 640, 1300, 28); radial_glow(ctx, 1400, 640, 520, GOLD, 0.3)
    P, O, a, f = PROOF_S; silhouette(ctx, P, O, 1240, 1060, 900, a, f)
    P, O, a, f = EM_S; silhouette(ctx, P, O, 1640, 1060, 840, a, f)
    hook(ctx, 560, 500, 1.0); title(ctx, 400, 162, 560); badge(ctx, 790, 162, 0.9)
    fill_rrect(ctx, 360, 720, 400, 70, 35, OLIVE); text(ctx, 'DETROIT', 560, 755, 40, '#ffffff')
    sparkles(ctx, w, h, 55, 9); frame_border(ctx, w, h); return s_

for name, fn in (('vertical_1080x1920', vertical), ('horizontal_3840x2160', horizontal)):
    s_ = fn(); png = os.path.join(OUT, f'tmp_{name}.png'); s_.write_to_png(png)
    Image.open(png).convert('RGB').save(os.path.join(OUT, f'gangstashorts_proof_thumbnail_{name}.jpg'), quality=95, subsampling=0)
    os.remove(png)
print('ok')
