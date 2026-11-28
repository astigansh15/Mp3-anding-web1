"""Cinematic art-deco thumbnail style (modeled on the user's Rakim example).

render(cfg, out_dir) -> writes <prefix>_thumbnail_vertical_1080x1920.jpg and _horizontal_3840x2160.jpg
cfg = dict(prefix, header, name, tagline, person=(P, O, action), scene=callable(ctx, x, y, w, h), neon='RECORDS')
"""
import cairo, math, random, os
from PIL import Image
from engine import *

GOLD = '#f2b632'
GOLD_D = '#a8741a'
DISPLAY = 'Anton'


def dtext(ctx, s, x, y, size, c=GOLD, align='center', seed=1, grit=0.9, family=DISPLAY):
    """Distressed condensed display text with a dark outline and speckle texture."""
    ctx.select_font_face(family, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    ext = ctx.text_extents(s)
    x0 = x - ext.x_advance / 2 if align == 'center' else x
    y0 = y + size * 0.36
    # drop shadow
    ctx.move_to(x0 + size * 0.03, y0 + size * 0.04)
    ctx.text_path(s)
    col(ctx, '#000000', 0.7)
    ctx.fill()
    ctx.move_to(x0, y0)
    ctx.text_path(s)
    ctx.set_line_width(size * 0.045)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    col(ctx, '#1a0e04')
    ctx.stroke_preserve()
    g = cairo.LinearGradient(0, y0 - size * 0.8, 0, y0)
    g.add_color_stop_rgb(0, *hx('#ffd45a'))
    g.add_color_stop_rgb(0.55, *hx(c))
    g.add_color_stop_rgb(1, *hx('#d8901e'))
    ctx.set_source(g)
    ctx.fill_preserve()
    # grit: dark speckles clipped to the letters
    ctx.save()
    ctx.clip()
    rng = random.Random(seed)
    n = int(ext.x_advance * size / 520 * grit)
    for i in range(n):
        px = x0 + rng.uniform(0, ext.x_advance)
        py = y0 - rng.uniform(0, size * 0.78)
        r = rng.uniform(0.5, 2.4) * size / 140
        fill_ellipse(ctx, px, py, r * rng.uniform(0.6, 1.6), r, '#3a2106', rng.uniform(0.35, 0.9))
    ctx.restore()
    ctx.new_path()
    return ext.x_advance


def diamond(ctx, x, y, r, t=0.0):
    radial_glow(ctx, x, y, r * 2.6, '#ffcf5a', 0.45)
    poly(ctx, [(x, y - r), (x + r, y), (x, y + r), (x - r, y)], '#7a5210')
    poly(ctx, [(x, y - r * 0.78), (x + r * 0.78, y), (x, y + r * 0.78), (x - r * 0.78, y)], '#f2b632')
    poly(ctx, [(x, y - r * 0.5), (x + r * 0.5, y), (x, y + r * 0.5), (x - r * 0.5, y)], '#ffe9a8')
    sparkle(ctx, x, y, r * 1.1, '#ffffff', 0.95)


def deco_frame(ctx, w, h, s):
    m = 26 * s
    for off, lw in ((0, 4), (16, 2)):
        rect_ = (m + off * s, m + off * s, w - 2 * (m + off * s), h - 2 * (m + off * s))
        ctx.rectangle(*rect_)
        ctx.set_line_width(lw * s)
        col(ctx, GOLD_D if off else GOLD)
        ctx.stroke()
    # stepped corners
    for cx_, cy_, dx, dy in ((m, m, 1, 1), (w - m, m, -1, 1), (m, h - m, 1, -1), (w - m, h - m, -1, -1)):
        line(ctx, cx_ + dx * 60 * s, cy_ + dy * 34 * s, cx_ + dx * 34 * s, cy_ + dy * 34 * s, 2 * s, GOLD)
        line(ctx, cx_ + dx * 34 * s, cy_ + dy * 34 * s, cx_ + dx * 34 * s, cy_ + dy * 60 * s, 2 * s, GOLD)
        diamond(ctx, cx_ + dx * 30 * s, cy_ + dy * 30 * s, 34 * s)
    # mid sparkles top & bottom
    for yy in (m, h - m):
        radial_glow(ctx, w / 2, yy, 70 * s, '#ffcf5a', 0.5)
        sparkle(ctx, w / 2, yy, 26 * s, '#fff3c4')
    # long thin rails along the top/bottom like the example
    for yy in (m + 34 * s, h - m - 34 * s):
        line(ctx, 120 * s, yy, w / 2 - 60 * s, yy, 1.5 * s, GOLD_D, cap=cairo.LINE_CAP_BUTT)
        line(ctx, w / 2 + 60 * s, yy, w - 120 * s, yy, 1.5 * s, GOLD_D, cap=cairo.LINE_CAP_BUTT)


def flourish(ctx, cx, cy, s):
    ctx.set_line_width(4 * s)
    col(ctx, GOLD)
    for k in (-1, 1):
        ctx.move_to(cx, cy)
        ctx.curve_to(cx + k * 60 * s, cy - 40 * s, cx + k * 120 * s, cy + 40 * s, cx + k * 170 * s, cy)
        ctx.curve_to(cx + k * 200 * s, cy - 22 * s, cx + k * 230 * s, cy - 10 * s, cx + k * 240 * s, cy + 6 * s)
        ctx.stroke()
        ctx.arc(cx + k * 110 * s, cy + 4 * s, 22 * s, 0, 2 * PI)
        ctx.stroke()
        line(ctx, cx + k * 250 * s, cy, cx + k * 430 * s, cy, 2 * s, GOLD_D, cap=cairo.LINE_CAP_BUTT)
    poly(ctx, [(cx, cy - 46 * s), (cx + 16 * s, cy), (cx, cy + 46 * s), (cx - 16 * s, cy)], GOLD)


def music_note(ctx, x, y, s, a=1.0):
    radial_glow(ctx, x, y, 40 * s, '#ffcf5a', 0.35 * a)
    fill_ellipse(ctx, x, y, 12 * s, 9 * s, '#ffcf5a', a)
    line(ctx, x + 11 * s, y, x + 11 * s, y - 46 * s, 4 * s, '#ffcf5a', a)
    line(ctx, x + 11 * s, y - 46 * s, x + 30 * s, y - 34 * s, 4 * s, '#ffcf5a', a)


def trivia_sign(ctx, x, y, s):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-0.06)
    radial_glow(ctx, 0, 0, 230 * s, '#ff2a2a', 0.35)
    fill_rrect(ctx, -150 * s, -62 * s, 300 * s, 124 * s, 6 * s, '#b3121b')
    rrect(ctx, -150 * s, -62 * s, 300 * s, 124 * s, 6 * s)
    ctx.set_line_width(5 * s)
    col(ctx, '#ff6b6b')
    ctx.stroke()
    dtext(ctx, 'TRIVIA', 0, 0, 78 * s, c='#ffe6c9', seed=9, grit=0.5)
    ctx.restore()


def shadow_figure(ctx, P, O, x, y, h, action='stand', facing='front', name=None, prop=None):
    """Artist drawn then darkened into a rim-lit shadow figure (no readable face)."""
    sw, sh = int(h * 1.3), int(h * 1.3)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, sw, sh)
    c2 = cairo.Context(surf)
    draw_person(c2, P, O, sw / 2, sh - 10, h, facing, 1.2, action, 'neutral')
    if prop:
        prop(c2, sw / 2, sh - 10, h)
    ox, oy = x - sw / 2, y - (sh - 10)
    # rim light
    for r, a in ((10, 0.35), (5, 0.6), (2.5, 0.9)):
        for k in range(10):
            ang = -PI / 2 + (k - 4.5) * 0.25
            ctx.save()
            ctx.translate(ox + math.cos(ang) * r, oy + math.sin(ang) * r)
            col(ctx, '#ffcf5a', a / 5)
            ctx.mask_surface(surf, 0, 0)
            ctx.restore()
    ctx.save()
    ctx.set_source_surface(surf, ox, oy)
    ctx.paint()
    # darken into a warm shadow, top brighter where the spotlight hits
    g = cairo.LinearGradient(0, oy, 0, oy + sh)
    g.add_color_stop_rgba(0, 0.12, 0.07, 0.02, 0.5)
    g.add_color_stop_rgba(0.5, 0.07, 0.04, 0.015, 0.72)
    g.add_color_stop_rgba(1, 0.03, 0.02, 0.01, 0.9)
    ctx.set_source(g)
    ctx.mask_surface(surf, ox, oy)
    ctx.restore()
    # face fully in shadow
    u = h / 100
    fill_ellipse(ctx, x, y - 91.5 * u, 8.6 * u, 10 * u, '#120a05', 0.96)
    # gold name chain stays visible
    if name:
        shy = y - 80 * u
        ctx.move_to(x - 4.8 * u, shy - 2 * u)
        ctx.curve_to(x - 5.2 * u, shy + 10 * u, x + 5.2 * u, shy + 10 * u, x + 4.8 * u, shy - 2 * u)
        ctx.set_line_width(1.1 * u)
        col(ctx, '#e8b34a')
        ctx.stroke()
        dtext(ctx, name, x, shy + 13 * u, 6.5 * u, seed=3, grit=0.4)


def audience(ctx, w, y, s, rng):
    """Foreground silhouettes seen from behind: hats, hair, chains, warm rim light."""
    xs = [w * 0.14, w * 0.37, w * 0.64, w * 0.87]
    kinds = ['bucket', 'flat', 'curls', 'fedora']
    for x, k in zip(xs, kinds):
        r = 95 * s
        cy = y
        radial_glow(ctx, x, cy - r * 0.2, r * 1.8, '#ffb347', 0.12)
        fill_rrect(ctx, x - r * 1.5, cy + r * 0.8, r * 3.0, r * 3.2, r * 0.9, '#120a06')
        fill_ellipse(ctx, x, cy, r * 0.82, r, '#0e0805')
        if k == 'bucket':
            ctx.move_to(x - r * 1.15, cy - r * 0.35)
            ctx.curve_to(x - r * 0.9, cy - r * 1.35, x + r * 0.9, cy - r * 1.35, x + r * 1.15, cy - r * 0.35)
            ctx.close_path()
            col(ctx, '#0e0805')
            ctx.fill()
        elif k == 'fedora':
            fill_ellipse(ctx, x, cy - r * 0.5, r * 1.4, r * 0.25, '#0e0805')
            fill_rrect(ctx, x - r * 0.8, cy - r * 1.35, r * 1.6, r * 0.9, r * 0.3, '#0e0805')
        elif k == 'curls':
            for i in range(14):
                a = i * 2 * PI / 14
                fill_ellipse(ctx, x + math.cos(a) * r * 0.85, cy - r * 0.1 + math.sin(a) * r * 0.95, r * 0.32, r * 0.32, '#0e0805')
            ctx.arc(x - r * 0.95, cy + r * 0.35, r * 0.16, 0, 2 * PI)
            ctx.set_line_width(3 * s)
            col(ctx, '#e8b34a')
            ctx.stroke()
        else:
            fill_rrect(ctx, x - r * 0.8, cy - r * 1.05, r * 1.6, r * 0.6, r * 0.2, '#0e0805')
        # rim light on top-right edge
        ctx.arc(x, cy, r * 0.98, -PI * 0.85, -PI * 0.15)
        ctx.set_line_width(3 * s)
        col(ctx, '#ffb347', 0.55)
        ctx.stroke()
        ctx.arc(x, cy + r * 1.9, r * 1.45, -PI * 0.9, -PI * 0.55)
        ctx.set_line_width(3 * s)
        col(ctx, '#ffb347', 0.35)
        ctx.stroke()
    if True:
        # chain on the first one
        ctx.arc(xs[0], y + 130 * s, 60 * s, 0.1 * PI, 0.9 * PI)
        ctx.set_line_width(4 * s)
        col(ctx, '#c9973a', 0.8)
        ctx.stroke()


def candle(ctx, x, y, s):
    radial_glow(ctx, x, y - 30 * s, 110 * s, '#ffb347', 0.45)
    fill_rrect(ctx, x - 22 * s, y - 50 * s, 44 * s, 60 * s, 8 * s, '#c97a22', 0.85)
    fill_ellipse(ctx, x, y - 40 * s, 8 * s, 14 * s, '#ffe9a8')


def warm_room(ctx, x, y, w, h, s, neon='JAZZ', seed=5):
    """Brick wall, sconces, frames, neon sign, spotlight - the shared cinematic stage."""
    vgrad(ctx, x, y, w, h, [(0, '#2a120a'), (1, '#120806')])
    rng = random.Random(seed)
    bh = 34 * s
    for row in range(int(h / bh) + 1):
        off = (row % 2) * 45 * s
        for k in range(-1, int(w / (90 * s)) + 2):
            c = rng.choice(['#3a1a10', '#45200f', '#32160c'])
            rect(ctx, x + k * 90 * s + off, y + row * bh, 86 * s, bh - 4 * s, c, 0.9)
    # neon sign
    nx, ny = x + w * 0.22, y + h * 0.2
    radial_glow(ctx, nx, ny, 220 * s, '#ff9a3c', 0.35)
    dtext(ctx, neon, nx, ny, 110 * s, c='#ffe0a0', seed=11, grit=0.2)
    # sconce + frames
    sx, sy = x + w * 0.1, y + h * 0.42
    radial_glow(ctx, sx, sy, 120 * s, '#ffb347', 0.5)
    fill_rrect(ctx, sx - 18 * s, sy - 30 * s, 36 * s, 60 * s, 8 * s, '#ffcf7a')
    for k, fx in enumerate((x + w * 0.04, x + w * 0.2)):
        fill_rrect(ctx, fx, y + h * 0.5, 130 * s, 170 * s, 4 * s, '#3a2412')
        rect(ctx, fx + 10 * s, y + h * 0.5 + 10 * s, 110 * s, 150 * s, '#24150c')
    # spotlight from the ceiling lamp
    lx, ly = x + w * 0.55, y + 20 * s
    g = cairo.LinearGradient(lx, ly, lx, y + h)
    g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.55)
    g.add_color_stop_rgba(1, 1, 0.8, 0.45, 0.06)
    poly(ctx, [(lx - 30 * s, ly), (lx + 30 * s, ly), (lx + 330 * s, y + h), (lx - 330 * s, y + h)])
    ctx.set_source(g)
    ctx.fill()
    fill_ellipse(ctx, lx, ly, 60 * s, 26 * s, '#ffe9a8')
    radial_glow(ctx, lx, ly, 160 * s, '#fff3c4', 0.6)
    for i in range(120):
        px = lx + rng.uniform(-280, 280) * s * rng.random()
        py = y + rng.uniform(0.05, 0.95) * h
        fill_ellipse(ctx, px, py, rng.uniform(1, 3) * s, rng.uniform(1, 3) * s, '#ffe9a8', rng.uniform(0.2, 0.8))


def vignette(ctx, w, h):
    g = cairo.RadialGradient(w / 2, h / 2, min(w, h) * 0.35, w / 2, h / 2, max(w, h) * 0.75)
    g.add_color_stop_rgba(0, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.75)
    ctx.rectangle(0, 0, w, h)
    ctx.set_source(g)
    ctx.fill()


def render(cfg, out_dir):
    P, O, action = cfg['person']
    prop = cfg.get('prop')
    extra = cfg.get('scene')
    # ---------------- vertical 1080x1920
    w, h = 1080, 1920
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h)
    ctx = cairo.Context(surf)
    rect(ctx, 0, 0, w, h, '#0a0604')
    sx, sy, sw_, sh_ = 70, 300, 940, 1120
    ctx.save()
    ctx.rectangle(sx, sy, sw_, sh_)
    ctx.clip()
    warm_room(ctx, sx, sy, sw_, sh_, 1.0, neon=cfg.get('neon', 'JAZZ'))
    if extra:
        extra(ctx, sx, sy, sw_, sh_, 1.0)
    for (nx, ny) in ((300, 470), (880, 650), (330, 880), (230, 380)):
        music_note(ctx, nx, ny, 1.0)
    radial_glow(ctx, 560, 900, 520, '#ffb347', 0.22)
    shadow_figure(ctx, P, O, 560, 1380, 960, action, cfg.get('facing', 'front'), cfg['chain'], prop)
    audience(ctx, w, 1290, 1.0, random.Random(3))
    for cx_ in (420, 610):
        candle(ctx, cx_, 1390, 1.0)
    trivia_sign(ctx, 850, 640, 0.95)
    ctx.restore()
    vignette(ctx, w, h)
    # header + divider
    hs = 190
    while hs > 90:
        ctx.select_font_face(DISPLAY, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        ctx.set_font_size(hs)
        if ctx.text_extents(cfg['header']).x_advance < 920:
            break
        hs -= 6
    dtext(ctx, cfg['header'], w / 2, 185, hs, seed=7)
    line(ctx, 100, 300, w - 100, 300, 3, GOLD, cap=cairo.LINE_CAP_BUTT)
    # bottom name panel
    fill_rrect(ctx, 60, 1420, w - 120, 400, 4, '#0b0704')
    for off, lw in ((0, 3), (14, 1.5)):
        ctx.rectangle(60 + off, 1420 + off, w - 120 - 2 * off, 400 - 2 * off)
        ctx.set_line_width(lw)
        col(ctx, GOLD if off == 0 else GOLD_D)
        ctx.stroke()
    ns = 300
    while ns > 120:
        ctx.select_font_face(DISPLAY, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        ctx.set_font_size(ns)
        if ctx.text_extents(cfg['name']).x_advance < w - 220:
            break
        ns -= 10
    dtext(ctx, cfg['name'], w / 2, 1590, ns, seed=13)
    if cfg.get('tagline'):
        dtext(ctx, cfg['tagline'], w / 2, 1745, 44, c='#e9c46a', seed=17, grit=0.3)
    flourish(ctx, w / 2, 1800, 0.85)
    deco_frame(ctx, w, h, 1.0)
    png = os.path.join(out_dir, 'tmp_v.png')
    surf.write_to_png(png)
    Image.open(png).convert('RGB').save(os.path.join(out_dir, f"{cfg['prefix']}_thumbnail_vertical_1080x1920.jpg"), quality=95,
                                        subsampling=0)
    os.remove(png)

    # ---------------- horizontal 3840x2160 (drawn at 1920x1080, x2)
    w, h, k = 1920, 1080, 2
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, w * k, h * k)
    ctx = cairo.Context(surf)
    ctx.scale(k, k)
    rect(ctx, 0, 0, w, h, '#0a0604')
    sx, sy, sw_, sh_ = 70, 70, 1100, 940
    ctx.save()
    ctx.rectangle(sx, sy, sw_, sh_)
    ctx.clip()
    warm_room(ctx, sx, sy, sw_, sh_, 0.9, neon=cfg.get('neon', 'JAZZ'))
    if extra:
        extra(ctx, sx, sy, sw_, sh_, 0.9)
    for (nx, ny) in ((260, 260), (1000, 420), (330, 620)):
        music_note(ctx, nx, ny, 0.9)
    radial_glow(ctx, 680, 520, 480, '#ffb347', 0.22)
    shadow_figure(ctx, P, O, 680, 1040, 820, action, cfg.get('facing', 'front'), cfg['chain'], prop)
    audience(ctx, sw_ + 140, 930, 0.85, random.Random(3))
    trivia_sign(ctx, 1010, 480, 0.85)
    ctx.restore()
    vignette(ctx, w, h)
    # right column: header + name panel
    fill_rrect(ctx, 1200, 70, 650, 940, 4, '#0b0704')
    ctx.rectangle(1200, 70, 650, 940)
    ctx.set_line_width(3)
    col(ctx, GOLD)
    ctx.stroke()
    words = cfg['header'].split()
    mid = (len(words) + 1) // 2
    dtext(ctx, ' '.join(words[:mid]), 1525, 210, 120, seed=7)
    dtext(ctx, ' '.join(words[mid:]), 1525, 340, 120, seed=8)
    line(ctx, 1240, 430, 1810, 430, 3, GOLD, cap=cairo.LINE_CAP_BUTT)
    ns = 260
    while ns > 100:
        ctx.select_font_face(DISPLAY, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        ctx.set_font_size(ns)
        if ctx.text_extents(cfg['name']).x_advance < 580:
            break
        ns -= 10
    dtext(ctx, cfg['name'], 1525, 640, ns, seed=13)
    if cfg.get('tagline'):
        dtext(ctx, cfg['tagline'], 1525, 820, 46, c='#e9c46a', seed=17, grit=0.3)
    flourish(ctx, 1525, 920, 0.6)
    deco_frame(ctx, w, h, 1.0)
    png = os.path.join(out_dir, 'tmp_h.png')
    surf.write_to_png(png)
    Image.open(png).convert('RGB').save(os.path.join(out_dir, f"{cfg['prefix']}_thumbnail_horizontal_3840x2160.jpg"), quality=95,
                                        subsampling=0)
    os.remove(png)
