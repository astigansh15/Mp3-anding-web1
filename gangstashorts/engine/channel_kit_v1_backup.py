"""gangstashorts channel kit: profile logo (800x800), watermark (150x150 PNG), banner lettering over art.
usage: python3 channel_kit.py <out_dir> [banner_art.png]
"""
import sys, os, math, random, cairo
from PIL import Image
from engine import *
from thumb_cinematic import dtext, diamond, GOLD, GOLD_D

OUT = sys.argv[1]
ART = sys.argv[2] if len(sys.argv) > 2 else None
os.makedirs(OUT, exist_ok=True)


def gold_grad(y0, y1):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for st, c in ((0, '#fff1b8'), (0.45, GOLD), (1, GOLD_D)):
        g.add_color_stop_rgb(st, *hx(c))
    return g


def text_on_circle(ctx, s, cx, cy, r, size, start, sweep, family='Anton', bottom=False):
    """Letters along an arc (centered on angle start, spread over sweep), upright for the top arc."""
    ctx.select_font_face(family, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    n = len(s)
    for i, ch in enumerate(s):
        if bottom:
            a = start + sweep / 2 - sweep * (i + 0.5) / n
        else:
            a = start - sweep / 2 + sweep * (i + 0.5) / n
        ctx.save()
        ctx.translate(cx + math.cos(a) * r, cy + math.sin(a) * r)
        ctx.rotate(a - PI / 2 if bottom else a + PI / 2)
        e = ctx.text_extents(ch)
        ctx.move_to(-e.x_advance / 2, size * 0.36)
        ctx.text_path(ch)
        ctx.set_line_width(5)
        col(ctx, '#000000')
        ctx.stroke_preserve()
        ctx.set_source(gold_grad(-size * 0.4, size * 0.4))
        ctx.fill()
        ctx.restore()


def vinyl(ctx, cx, cy, r):
    fill_ellipse(ctx, cx, cy, r, r, '#0b0704')
    for k in range(7):
        ctx.arc(cx, cy, r * (0.45 + k * 0.075), 0, 2 * PI)
        ctx.set_line_width(2)
        col(ctx, '#2a1d10')
        ctx.stroke()
    # gold sheen
    ctx.save()
    ctx.arc(cx, cy, r, 0, 2 * PI)
    ctx.clip()
    g = cairo.LinearGradient(cx - r, cy - r, cx + r, cy + r)
    g.add_color_stop_rgba(0.35, 1, 0.85, 0.4, 0.0)
    g.add_color_stop_rgba(0.5, 1, 0.85, 0.4, 0.18)
    g.add_color_stop_rgba(0.65, 1, 0.85, 0.4, 0.0)
    ctx.rectangle(cx - r, cy - r, 2 * r, 2 * r)
    ctx.set_source(g)
    ctx.fill()
    ctx.restore()


def logo(size=800, ring_text=True, bg=True):
    s = size / 800
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size)
    ctx = cairo.Context(surf)
    ctx.scale(s, s)
    c = 400
    if bg:
        g = cairo.RadialGradient(c, c - 80, 40, c, c, 400)
        g.add_color_stop_rgb(0, *hx('#3a1d0b'))
        g.add_color_stop_rgb(1, *hx('#060403'))
        ctx.rectangle(0, 0, 800, 800)
        ctx.set_source(g)
        ctx.fill()
    # YouTube crops a circle: keep everything inside r=380
    vinyl(ctx, c, c, 300)
    radial_glow(ctx, c, c, 330, '#ffcf5a', 0.22)
    for rr, lw, cc in ((372, 10, GOLD), (352, 3, GOLD_D), (300, 4, GOLD)):
        ctx.arc(c, c, rr, 0, 2 * PI)
        ctx.set_line_width(lw)
        col(ctx, cc)
        ctx.stroke()
    if ring_text:
        text_on_circle(ctx, 'GANGSTASHORTS', c, c, 326, 40, -PI / 2, 2.35)
        text_on_circle(ctx, 'HIP HOP LEGENDS', c, c, 326, 32, PI / 2, 1.9, bottom=True)
    for a in (PI, 0):
        diamond(ctx, c + math.cos(a) * 326, c + math.sin(a) * 326, 26)
    # big GS monogram
    dtext(ctx, 'GS', c, c + 10, 330, seed=21, grit=0.55)
    # small crown above
    pts = [(c - 70, 210), (c - 70, 160), (c - 35, 190), (c, 145), (c + 35, 190), (c + 70, 160), (c + 70, 210)]
    poly(ctx, pts, GOLD)
    ctx.set_line_width(4)
    poly(ctx, pts)
    col(ctx, '#000')
    ctx.stroke()
    for x in (c - 70, c, c + 70):
        fill_ellipse(ctx, x, 150 if x == c else 158, 9, 9, '#fff1b8')
    return surf


def bottom_arc_fix():
    pass


# ---- profile logo 800x800 (JPG + PNG)
surf = logo(800)
p = os.path.join(OUT, '_logo.png')
surf.write_to_png(p)
Image.open(p).convert('RGB').save(os.path.join(OUT, 'gangstashorts_channel_logo_800x800.png'))
Image.open(p).convert('RGB').save(os.path.join(OUT, 'gangstashorts_channel_logo_800x800.jpg'), quality=95)
os.remove(p)

# ---- watermark 150x150 transparent (no ring text, readable tiny)
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 600, 600)
ctx = cairo.Context(surf)
fill_ellipse(ctx, 300, 300, 288, 288, '#0b0704')
ctx.arc(300, 300, 282, 0, 2 * PI)
ctx.set_line_width(16)
col(ctx, GOLD)
ctx.stroke()
dtext(ctx, 'GS', 300, 310, 330, seed=21, grit=0.35)
p = os.path.join(OUT, '_wm.png')
surf.write_to_png(p)
Image.open(p).resize((150, 150), Image.LANCZOS).save(os.path.join(OUT, 'gangstashorts_channel_watermark_150x150.png'))
os.remove(p)

# ---- banner 2560x1440 (safe area for all devices: centre 1546x423)
if ART:
    W_, H_ = 2560, 1440
    im = Image.open(ART).convert('RGB')
    # cover-crop to 16:9
    r = max(W_ / im.width, H_ / im.height)
    im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
    l, t = (im.width - W_) // 2, (im.height - H_) // 2
    im = im.crop((l, t, l + W_, t + H_))
    im.save('/tmp/_ban.png')
    surf = cairo.ImageSurface.create_from_png('/tmp/_ban.png')
    ctx = cairo.Context(surf)
    sx, sy, sw, sh = (W_ - 1546) / 2, (H_ - 423) / 2, 1546, 423
    # darken safe band for legibility
    vgrad(ctx, 0, sy - 140, W_, 140, [(0, '#000000', 0.0), (1, '#000000', 0.55)])
    rect(ctx, 0, sy, W_, sh, '#000000', 0.55)
    vgrad(ctx, 0, sy + sh, W_, 140, [(0, '#000000', 0.55), (1, '#000000', 0.0)])
    # gold rules framing the safe area
    for yy in (sy + 8, sy + sh - 8):
        line(ctx, sx - 260, yy, sx + sw + 260, yy, 3, GOLD, cap=cairo.LINE_CAP_BUTT)
    for xx in (sx - 260, sx + sw + 260):
        diamond(ctx, xx, sy + 8, 22)
        diamond(ctx, xx, sy + sh - 8, 22)
    # logo medallion on the left of the safe area
    lg = logo(330, ring_text=False, bg=False)
    ctx.set_source_surface(lg, sx + 10, sy + (sh - 330) / 2)
    ctx.paint()
    # title + tagline
    tx = sx + 360 + (sw - 360) / 2
    dtext(ctx, 'GANGSTASHORTS', tx, sy + 175, 170, seed=31, grit=0.6)
    line(ctx, tx - 520, sy + 268, tx + 520, sy + 268, 3, GOLD_D, cap=cairo.LINE_CAP_BUTT)
    dtext(ctx, "HIP HOP LEGENDS' STORIES IN 60 SECONDS", tx, sy + 330, 54, c='#ffe6c9', seed=33, grit=0.25)
    dtext(ctx, 'NEW SHORTS EVERY WEEK', tx, sy + 395, 36, c='#e9c46a', seed=35, grit=0.2)
    surf.write_to_png('/tmp/_ban_out.png')
    Image.open('/tmp/_ban_out.png').convert('RGB').save(os.path.join(OUT, 'gangstashorts_channel_banner_2560x1440.jpg'),
                                                        quality=92, subsampling=0)
    # preview with the safe area marked (for checking only)
    pv = Image.open('/tmp/_ban_out.png').convert('RGB').resize((1280, 720))
    pv.save(os.path.join(OUT, '_banner_preview.jpg'), quality=85)
print('ok')
