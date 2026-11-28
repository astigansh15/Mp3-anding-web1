import cairo, sys, os, random, math
from PIL import Image
from engine import *
import scenes_tupac as S

OUT = sys.argv[1]


def silhouette(ctx, x, y, h, t=1.3):
    """Draw Tupac as a shadowed silhouette with gold rim light (no real face)."""
    pad = int(h * 0.6)
    sw, sh = int(h * 1.2), int(h * 1.25)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, sw, sh)
    c2 = cairo.Context(surf)
    # Tupac 1996 likeness: slim athletic build, bald head with front-tied bandana, open jacket over tank, chain
    O = outfit(shirt='#fff', jacket='#111', pants='#111', shoes='#111', chain='gold', pendant=None,
               hat=('bandana_front', '#111'))
    draw_person(c2, S.TUPAC, O, sw / 2, sh - 10, h, 'front', t, 'power', 'neutral')
    ox, oy = x - sw / 2, y - (sh - 10)
    # glow / rim
    for r, a in ((18, 0.25), (10, 0.45), (5, 0.9)):
        for k in range(12):
            ang = k * 2 * PI / 12
            ctx.save()
            ctx.translate(ox + math.cos(ang) * r, oy + math.sin(ang) * r)
            col(ctx, THEME['gold'], a / 6)
            ctx.mask_surface(surf, 0, 0)
            ctx.restore()
    # dark body fill
    g = cairo.LinearGradient(0, oy, 0, oy + sh)
    g.add_color_stop_rgb(0, 0.10, 0.07, 0.12)
    g.add_color_stop_rgb(1, 0.02, 0.02, 0.03)
    ctx.save()
    ctx.translate(ox, oy)
    ctx.set_source(g)
    ctx.translate(0, 0)
    ctx.restore()
    ctx.save()
    ctx.set_source(g)
    ctx.mask_surface(surf, ox, oy)
    ctx.restore()
    # gold chain + hoop earrings hints (signature accessories)
    u = h / 100
    head_cy = y - 91.5 * u
    for k in (-1, 1):
        ctx.arc(x + k * 8.2 * u * 0.97, head_cy + 9.6 * u * 0.36, 8.2 * u * 0.12, 0, 2 * PI)
        ctx.set_line_width(0.8 * u)
        col(ctx, THEME['gold'])
        ctx.stroke()
    sh_y = y - 80 * u
    ctx.move_to(x - 4.6 * u, sh_y - 2 * u)
    ctx.curve_to(x - 5 * u, sh_y + 9 * u, x + 5 * u, sh_y + 9 * u, x + 4.6 * u, sh_y - 2 * u)
    ctx.set_line_width(1.2 * u)
    col(ctx, THEME['gold'])
    ctx.stroke()
    fill_ellipse(ctx, x, sh_y + 8.5 * u, 2.6 * u, 3 * u, THEME['gold'])
    sparkle(ctx, x + 2 * u, sh_y + 7 * u, 3 * u, '#ffffff')
    # bandana knot rim highlight
    star(ctx, x, head_cy - 9.6 * u * 0.95, 2.2 * u, 0.8 * u, 4, 0.4, THEME['gold'], 0.55)


def bursts(ctx, cx, cy, R, t, n=22):
    for k in range(n):
        a = t + k * 2 * PI / n
        ctx.move_to(cx, cy)
        ctx.line_to(cx + math.cos(a - 0.07) * R, cy + math.sin(a - 0.07) * R)
        ctx.line_to(cx + math.cos(a + 0.07) * R, cy + math.sin(a + 0.07) * R)
        ctx.close_path()
        col(ctx, THEME['gold'] if k % 2 else THEME['red'], 0.22)
        ctx.fill()


def frame_border(ctx, w, h, s=1.0):
    m = 22 * s
    ctx.save()
    ctx.rectangle(0, 0, w, h)
    rrect(ctx, m + 18 * s, m + 18 * s, w - 2 * (m + 18 * s), h - 2 * (m + 18 * s), 26 * s)
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    col(ctx, '#0b0b0b')
    ctx.fill()
    ctx.restore()
    for off, lw, c in ((0, 10, THEME['gold']), (14, 5, THEME['red']), (24, 2.5, THEME['gold'])):
        rrect(ctx, m + off * s, m + off * s, w - 2 * (m + off * s), h - 2 * (m + off * s), (34 - off * 0.4) * s)
        ctx.set_line_width(lw * s)
        col(ctx, c)
        ctx.stroke()
    n = 40
    per = 2 * (w + h)
    for i in range(n):
        d = i / n * per
        if d < w:
            px, py = d, m
        elif d < w + h:
            px, py = w - m, d - w
        elif d < 2 * w + h:
            px, py = w - (d - w - h), h - m
        else:
            px, py = m, h - (d - 2 * w - h)
        star(ctx, px, py, 9 * s, 4 * s, 4, PI / 4, THEME['red'] if i % 2 else '#ffffff')
    for cx_, cy_ in ((m + 6 * s, m + 6 * s), (w - m - 6 * s, m + 6 * s), (m + 6 * s, h - m - 6 * s), (w - m - 6 * s, h - m - 6 * s)):
        star(ctx, cx_, cy_, 30 * s, 13 * s, 8, 0.3, THEME['gold'])
        fill_ellipse(ctx, cx_, cy_, 11 * s, 11 * s, THEME['red'])


def hook_panel(ctx, cx, cy, s):
    w, h = 900 * s, 300 * s
    fill_rrect(ctx, cx - w / 2 + 10 * s, cy - h / 2 + 12 * s, w, h, 34 * s, '#000000', 0.6)
    fill_rrect(ctx, cx - w / 2, cy - h / 2, w, h, 34 * s, '#0b0b0b', 0.92)
    rrect(ctx, cx - w / 2, cy - h / 2, w, h, 34 * s)
    ctx.set_line_width(7 * s)
    col(ctx, THEME['gold'])
    ctx.stroke()
    text(ctx, 'IT TOOK NEARLY 30 YEARS', cx, cy - 80 * s, 60 * s, THEME['gold'], outline='#000', ow=5 * s)
    text(ctx, 'TO CONVICT ANYONE OF', cx, cy, 54 * s, '#ffffff', outline='#000', ow=5 * s)
    text(ctx, 'KILLING TUPAC SHAKUR', cx, cy + 80 * s, 60 * s, '#ff4d6d', outline='#000', ow=5 * s)


def badge(ctx, x, y, s):
    star(ctx, x, y, 100 * s, 76 * s, 16, 0.2, THEME['red'])
    star(ctx, x, y, 88 * s, 68 * s, 16, -0.2, THEME['gold'])
    fill_ellipse(ctx, x, y, 66 * s, 66 * s, '#0b0b0b')
    text(ctx, 'TRIVIA', x, y, 33 * s, THEME['gold'])


def vegas_bg(ctx, w, h, horizon):
    vgrad(ctx, 0, 0, w, horizon + 140, [(0, '#090522'), (0.55, '#2c0f4a'), (1, '#9b2d5f')])
    rng = random.Random(2)
    for i in range(int(w * h / 9000)):
        x, y = rng.uniform(0, w), rng.uniform(0, horizon * 0.7)
        fill_ellipse(ctx, x, y, rng.uniform(1.2, 3), rng.uniform(1.2, 3), '#ffffff', rng.uniform(0.4, 1))
    for bx in (w * 0.2, w * 0.8):
        for a in (-PI / 2 - 0.3, -PI / 2 + 0.25):
            g = cairo.LinearGradient(bx, horizon, bx + math.cos(a) * h, horizon + math.sin(a) * h)
            g.add_color_stop_rgba(0, 1, 1, 0.85, 0.3)
            g.add_color_stop_rgba(1, 1, 1, 0.85, 0)
            ctx.move_to(bx, horizon)
            ctx.line_to(bx + math.cos(a - 0.05) * h * 1.3, horizon + math.sin(a - 0.05) * h * 1.3)
            ctx.line_to(bx + math.cos(a + 0.05) * h * 1.3, horizon + math.sin(a + 0.05) * h * 1.3)
            ctx.close_path()
            ctx.set_source(g)
            ctx.fill()
    for off in range(0, int(w), 1080):
        ctx.save()
        ctx.translate(off, 0)
        S.skyline(ctx, 1.0, 11 + off, horizon, '#1a0f33', '#ffcf6b', hmin=180, hmax=460)
        ctx.restore()
    rect(ctx, 0, horizon, w, h - horizon, '#1d1724')
    for i in range(int(w / 120) + 2):
        line(ctx, i * 120, horizon, i * 120 - 200, h, 3, '#ffffff', 0.05)


def sparkles(ctx, w, h, n, seed):
    rng = random.Random(seed)
    for i in range(n):
        sparkle(ctx, rng.uniform(60, w - 60), rng.uniform(60, h - 60), rng.uniform(8, 22), '#fff3b0', rng.uniform(0.6, 1))


def vertical():
    w, h = 1080, 1920
    s_ = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h)
    ctx = cairo.Context(s_)
    vegas_bg(ctx, w, h, 1250)
    bursts(ctx, 540, 1000, 1100, 0.2)
    # marquee
    fill_rrect(ctx, 70, 1080, 300, 120, 16, '#7a0f2b')
    for i in range(10):
        fill_ellipse(ctx, 95 + i * 28, 1094, 6, 6, '#fff3b0')
        fill_ellipse(ctx, 95 + i * 28, 1186, 6, 6, '#fff3b0')
    text(ctx, 'CASINO', 220, 1140, 52, '#ffe066', outline='#5a0018', ow=4)
    S.palm(ctx, 1000, 1400, 520, 1.0, 1.4)
    radial_glow(ctx, 540, 1000, 460, '#ffcf6b', 0.35)
    silhouette(ctx, 540, 1720, 1040)
    hook_panel(ctx, 540, 520, 1.0)
    badge(ctx, 128, 176, 0.95)
    fill_rrect(ctx, 240, 120, 600, 110, 55, '#0b0b0b')
    rrect(ctx, 240, 120, 600, 110, 55)
    ctx.set_line_width(5)
    col(ctx, THEME['gold'])
    ctx.stroke()
    text(ctx, 'DID YOU KNOW?', 540, 175, 62, THEME['gold'])
    fill_rrect(ctx, 290, 1745, 500, 80, 40, THEME['red'])
    text(ctx, 'LAS VEGAS • 1996', 540, 1785, 40, '#ffffff')
    sparkles(ctx, w, h, 40, 5)
    frame_border(ctx, w, h)
    return s_


def horizontal():
    w, h = 1920, 1080
    k = 2
    s_ = cairo.ImageSurface(cairo.FORMAT_RGB24, w * k, h * k)
    ctx = cairo.Context(s_)
    ctx.scale(k, k)
    vegas_bg(ctx, w, h, 820)
    bursts(ctx, 1420, 560, 1100, 0.2, 28)
    S.palm(ctx, 1840, 980, 520, 1.0, 1.4)
    S.palm(ctx, 990, 960, 440, 1.0, 0.4)
    fill_rrect(ctx, 1040, 640, 300, 120, 16, '#7a0f2b')
    for i in range(10):
        fill_ellipse(ctx, 1065 + i * 28, 654, 6, 6, '#fff3b0')
        fill_ellipse(ctx, 1065 + i * 28, 746, 6, 6, '#fff3b0')
    text(ctx, 'CASINO', 1190, 700, 52, '#ffe066', outline='#5a0018', ow=4)
    radial_glow(ctx, 1450, 560, 440, '#ffcf6b', 0.35)
    silhouette(ctx, 1450, 1050, 940)
    fill_rrect(ctx, 130, 110, 560, 104, 52, '#0b0b0b')
    rrect(ctx, 130, 110, 560, 104, 52)
    ctx.set_line_width(5)
    col(ctx, THEME['gold'])
    ctx.stroke()
    text(ctx, 'DID YOU KNOW?', 410, 162, 58, THEME['gold'])
    hook_panel(ctx, 560, 470, 1.05)
    badge(ctx, 800, 162, 0.9)
    fill_rrect(ctx, 310, 760, 500, 80, 40, THEME['red'])
    text(ctx, 'LAS VEGAS • 1996', 560, 800, 40, '#ffffff')
    sparkles(ctx, w, h, 55, 9)
    frame_border(ctx, w, h)
    return s_


for name, fn in (('vertical_1080x1920', vertical), ('horizontal_3840x2160', horizontal)):
    surf = fn()
    png = os.path.join(OUT, f'tmp_{name}.png')
    surf.write_to_png(png)
    Image.open(png).convert('RGB').save(os.path.join(OUT, f'gangstashorts_tupac_death_thumbnail_{name}.jpg'),
                                        quality=95, subsampling=0)
    os.remove(png)
print('ok')
