import cairo, sys, os, random, math
from PIL import Image
from engine import *
import scenes_eminem as S

OUT = sys.argv[1]
PINK, SILVER = THEME['gold'], THEME['red']


def silhouette(ctx, P, O, x, y, h, rim=PINK, action='stand', hoops=False, facing='front'):
    sw, sh = int(h * 1.2), int(h * 1.25)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, sw, sh)
    c2 = cairo.Context(surf)
    draw_person(c2, P, O, sw / 2, sh - 10, h, facing, 1.3, action, 'neutral')
    ox, oy = x - sw / 2, y - (sh - 10)
    for r, a in ((16, 0.25), (8, 0.5), (4, 0.9)):
        for k in range(12):
            ang = k * 2 * PI / 12
            ctx.save()
            ctx.translate(ox + math.cos(ang) * r, oy + math.sin(ang) * r)
            col(ctx, rim, a / 6)
            ctx.mask_surface(surf, 0, 0)
            ctx.restore()
    g = cairo.LinearGradient(0, oy, 0, oy + sh)
    g.add_color_stop_rgb(0, 0.10, 0.07, 0.14)
    g.add_color_stop_rgb(1, 0.02, 0.02, 0.04)
    ctx.save()
    ctx.set_source(g)
    ctx.mask_surface(surf, ox, oy)
    ctx.restore()
    u = h / 100
    if hoops:
        hcy = y - 91.5 * u
        for k in (-1, 1):
            ctx.arc(x + k * 8.2 * u * 0.97, hcy + 9.6 * u * 0.42, 8.2 * u * 0.2, 0, 2 * PI)
            ctx.set_line_width(0.9 * u)
            col(ctx, '#f2c14e')
            ctx.stroke()
    if O.get('chain'):
        sh_y = y - 80 * u
        cc = '#f2c14e' if O['chain'] == 'gold' else '#d9dde3'
        ctx.move_to(x - 4.6 * u, sh_y - 2 * u)
        ctx.curve_to(x - 5 * u, sh_y + 9 * u, x + 5 * u, sh_y + 9 * u, x + 4.6 * u, sh_y - 2 * u)
        ctx.set_line_width(1.1 * u)
        col(ctx, cc)
        ctx.stroke()
        fill_ellipse(ctx, x, sh_y + 8.5 * u, 2.4 * u, 2.8 * u, cc)


def _o(**kw):
    extra = {k: kw.pop(k) for k in ('hood', 'heels') if k in kw}
    o = outfit(**kw)
    o.update(extra)
    return o


# Likeness silhouettes (2010-2013 era), no faces:
# Eminem: medium build, buzz cut under a cap, hoodie, mic in hand.
# Rihanna: slimmer, long hair, statement hoops, fitted dress, heels, hand on hip (glamorous, never sexualized).
# Jay-Z: tallest, fitted cap, blazer over shirt, chain, relaxed stance.
CAST = [
    (S.EMINEM, _o(shirt='#fff', jacket='#111', pants='#111', shoes='#111', hat=('cap', '#111'), chain='silver', hood=True), 'mic', False, 'r'),
    (S.RIHANNA, _o(shirt='#fff', pants='#111', shoes='#111', dress='#111', chain='gold', heels=True), 'hip', True, 'front'),
    (S.JAYZ, _o(shirt='#fff', jacket='#111', pants='#111', shoes='#111', hat=('cap', '#111'), chain='gold'), 'stand', False, 'l'),
]


def bursts(ctx, cx, cy, R, n=24):
    for k in range(n):
        a = 0.2 + k * 2 * PI / n
        ctx.move_to(cx, cy)
        ctx.line_to(cx + math.cos(a - 0.06) * R, cy + math.sin(a - 0.06) * R)
        ctx.line_to(cx + math.cos(a + 0.06) * R, cy + math.sin(a + 0.06) * R)
        ctx.close_path()
        col(ctx, PINK if k % 2 else SILVER, 0.18)
        ctx.fill()


def subway_bg(ctx, w, h, s):
    vgrad(ctx, 0, 0, w, h, [(0, '#c9ced6'), (1, '#8d95a1')])
    for wx in range(int(60 * s), int(w), int(520 * s)):
        fill_rrect(ctx, wx, 330 * s, 460 * s, 330 * s, 26 * s, '#10131a')
        for k in range(6):
            line(ctx, wx + 20 * s + (k * 70 * s) % (300 * s), 370 * s + k * 42 * s, wx + 180 * s + (k * 70 * s) % (300 * s),
                 370 * s + k * 42 * s, 6 * s, '#ffd27a', 0.7)
    line(ctx, 0, 300 * s, w, 300 * s, 10 * s, '#e6e9ee')
    for k in range(int(w / (180 * s)) + 1):
        sx = 90 * s + k * 180 * s
        line(ctx, sx, 300 * s, sx, 380 * s, 5 * s, '#3a3a3a')
        ctx.arc(sx, 398 * s, 18 * s, 0, 2 * PI)
        ctx.set_line_width(5 * s)
        col(ctx, '#ffd60a')
        ctx.stroke()
    rect(ctx, 0, h * 0.78, w, h * 0.22, '#5b5f66')


def phone(ctx, x, y, sc):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(sc, sc)
    ctx.rotate(0.08)
    fill_rrect(ctx, -150, -240, 300, 480, 36, '#111115')
    fill_rrect(ctx, -134, -220, 268, 440, 24, '#ffffff')
    text(ctx, 'EMINEM SAVED', 0, -170, 30, '#111')
    text(ctx, 'RIHANNA', 0, -130, 30, '#111')
    text(ctx, 'FROM JAY-Z?!', 0, -90, 30, '#e01e37')
    S.silhouettes_post(ctx, -120, -60, 240, 170, 1.0)
    fill_ellipse(ctx, -100, 150, 14, 14, '#e01e37')
    text(ctx, '2.4M likes', -78, 150, 22, '#111', align='left')
    ctx.restore()


def stamp_static(ctx, s_, x, y, size, rot=-0.12, c='#e01e37'):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    w = text_w(ctx, s_, size) + 50
    fill_rrect(ctx, -w / 2, -size * 0.72, w, size * 1.44, 14, '#ffffff', 0.85)
    rrect(ctx, -w / 2, -size * 0.72, w, size * 1.44, 14)
    ctx.set_line_width(size * 0.11)
    col(ctx, c)
    ctx.stroke()
    text(ctx, s_, 0, 0, size, c)
    ctx.restore()


def hook(ctx, cx, cy, s):
    w, h = 920 * s, 260 * s
    fill_rrect(ctx, cx - w / 2, cy - h / 2, w, h, 30 * s, '#0b0b10', 0.93)
    rrect(ctx, cx - w / 2, cy - h / 2, w, h, 30 * s)
    ctx.set_line_width(6 * s)
    col(ctx, PINK)
    ctx.stroke()
    text(ctx, 'DID EMINEM REALLY', cx, cy - 70 * s, 54 * s, '#ffffff', outline='#000', ow=5 * s)
    text(ctx, 'SAVE RIHANNA', cx, cy, 64 * s, PINK, outline='#000', ow=5 * s)
    text(ctx, 'FROM JAY-Z?', cx, cy + 70 * s, 54 * s, '#ffffff', outline='#000', ow=5 * s)


def badge(ctx, x, y, s):
    star(ctx, x, y, 96 * s, 72 * s, 16, 0.2, SILVER)
    star(ctx, x, y, 84 * s, 64 * s, 16, -0.2, PINK)
    fill_ellipse(ctx, x, y, 62 * s, 62 * s, '#0b0b10')
    text(ctx, 'TRIVIA', x, y, 31 * s, PINK)


def frame_border(ctx, w, h):
    m = 22
    ctx.save()
    ctx.rectangle(0, 0, w, h)
    rrect(ctx, m + 18, m + 18, w - 2 * (m + 18), h - 2 * (m + 18), 26)
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    col(ctx, '#0b0b10')
    ctx.fill()
    ctx.restore()
    for off, lw, c in ((0, 10, PINK), (14, 5, SILVER), (24, 2.5, PINK)):
        rrect(ctx, m + off, m + off, w - 2 * (m + off), h - 2 * (m + off), 34 - off * 0.4)
        ctx.set_line_width(lw)
        col(ctx, c)
        ctx.stroke()
    for cx_, cy_ in ((m + 6, m + 6), (w - m - 6, m + 6), (m + 6, h - m - 6), (w - m - 6, h - m - 6)):
        star(ctx, cx_, cy_, 30, 13, 8, 0.3, PINK)
        fill_ellipse(ctx, cx_, cy_, 11, 11, SILVER)


def sparkles(ctx, w, h, n, seed):
    rng = random.Random(seed)
    for i in range(n):
        sparkle(ctx, rng.uniform(60, w - 60), rng.uniform(60, h - 60), rng.uniform(8, 22), '#ffffff', rng.uniform(0.6, 1))


def vertical():
    w, h = 1080, 1920
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h)
    ctx = cairo.Context(surf)
    subway_bg(ctx, w, h, 1.0)
    bursts(ctx, 540, 1250, 1200)
    radial_glow(ctx, 540, 1250, 520, PINK, 0.3)
    for (P, O, act, hp, fc), (x, hh) in zip(CAST, ((250, 730), (540, 735), (830, 800))):
        silhouette(ctx, P, O, x, 1800, hh, action=act, hoops=hp, facing=fc)
    phone(ctx, 830, 760, 0.62)
    stamp_static(ctx, 'NO PROOF', 330, 800, 76)
    hook(ctx, 540, 480, 1.0)
    fill_rrect(ctx, 240, 110, 600, 110, 55, '#0b0b10')
    rrect(ctx, 240, 110, 600, 110, 55)
    ctx.set_line_width(5)
    col(ctx, PINK)
    ctx.stroke()
    text(ctx, 'DID YOU KNOW?', 540, 165, 60, PINK)
    badge(ctx, 128, 166, 0.95)
    sparkles(ctx, w, h, 40, 3)
    frame_border(ctx, w, h)
    return surf


def horizontal():
    w, h = 1920, 1080
    k = 2
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, w * k, h * k)
    ctx = cairo.Context(surf)
    ctx.scale(k, k)
    subway_bg(ctx, w, h, 1.0)
    bursts(ctx, 1380, 640, 1300, 28)
    radial_glow(ctx, 1380, 640, 520, PINK, 0.3)
    for (P, O, act, hp, fc), (x, hh) in zip(CAST, ((1110, 790), (1380, 795), (1650, 860))):
        silhouette(ctx, P, O, x, 1060, hh, action=act, hoops=hp, facing=fc)
    hook(ctx, 540, 470, 1.0)
    phone(ctx, 420, 800, 0.5)
    stamp_static(ctx, 'NO PROOF', 760, 820, 70)
    fill_rrect(ctx, 120, 110, 560, 104, 52, '#0b0b10')
    rrect(ctx, 120, 110, 560, 104, 52)
    ctx.set_line_width(5)
    col(ctx, PINK)
    ctx.stroke()
    text(ctx, 'DID YOU KNOW?', 400, 162, 58, PINK)
    badge(ctx, 790, 162, 0.9)
    sparkles(ctx, w, h, 55, 9)
    frame_border(ctx, w, h)
    return surf


for name, fn in (('vertical_1080x1920', vertical), ('horizontal_3840x2160', horizontal)):
    s_ = fn()
    png = os.path.join(OUT, f'tmp_{name}.png')
    s_.write_to_png(png)
    Image.open(png).convert('RGB').save(os.path.join(OUT, f'gangstashorts_eminem_rihanna_thumbnail_{name}.jpg'),
                                        quality=95, subsampling=0)
    os.remove(png)
print('ok')
