"""Overlay gold deco lettering on AI-generated thumbnail artwork.
usage: python3 thumb_overlay.py <art.png> <out.jpg> <vertical|horizontal> <header> <name> <tagline> <chain_text> <chain_x> <chain_y> <sign_x> <sign_y> <sign_w> <sign_h>
"""
import sys, cairo
from PIL import Image
from engine import *
from thumb_cinematic import dtext, deco_frame, flourish, trivia_sign, GOLD, GOLD_D, DISPLAY

art, out, orient, header, name, tagline, chain_text = sys.argv[1:8]
cx, cy, sx, sy, sw, sh = map(float, sys.argv[8:14])
im = Image.open(art).convert('RGBA')
if orient == 'horizontal':
    W_, H_, k = 1920, 1080, 2
else:
    W_, H_, k = 1080, 1920, 1
im = im.resize((W_ * k, H_ * k), Image.LANCZOS)
im.save('/tmp/_art.png')
surf = cairo.ImageSurface.create_from_png('/tmp/_art.png')
ctx = cairo.Context(surf)
ctx.scale(k, k)


def fit(s, maxw, start):
    size = start
    ctx.select_font_face(DISPLAY, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    while size > 40:
        ctx.set_font_size(size)
        if ctx.text_extents(s).x_advance < maxw:
            return size
        size -= 4
    return size


# chain pendant text (like the RAKIM chain in the example)
if chain_text != '-':
    dtext(ctx, chain_text, cx, cy, 40 if orient == 'vertical' else 30, seed=3, grit=0.3)
# TRIVIA inside the red sign
if sw < 0:
    trivia_sign(ctx, sx, sy, sh)
elif sw > 0:
    dtext(ctx, 'TRIVIA', sx, sy, min(sh * 0.62, sw * 0.32), c='#ffe6c9', seed=9, grit=0.4)

if orient == 'vertical':
    # darken top band + header
    vgrad(ctx, 0, 0, W_, 330, [(0, '#000000', 0.92), (1, '#000000', 0.0)])
    hs = fit(header, 900, 200)
    dtext(ctx, header, W_ / 2, 165, hs, seed=7)
    line(ctx, 100, 268, (sx - sw / 2 - 30) if (sw > 0 and sy - sh / 2 < 290) else W_ - 100, 268, 3, GOLD, cap=cairo.LINE_CAP_BUTT)
    # bottom name panel
    vgrad(ctx, 0, 1300, W_, 140, [(0, '#000000', 0.0), (1, '#000000', 0.85)])
    fill_rrect(ctx, 50, 1420, W_ - 100, 410, 4, '#0b0704', 0.93)
    for off, lw in ((0, 3), (14, 1.5)):
        ctx.rectangle(50 + off, 1420 + off, W_ - 100 - 2 * off, 410 - 2 * off)
        ctx.set_line_width(lw)
        col(ctx, GOLD if off == 0 else GOLD_D)
        ctx.stroke()
    ns = fit(name, W_ - 200, 320)
    dtext(ctx, name, W_ / 2, 1595, ns, seed=13)
    if tagline != '-':
        dtext(ctx, tagline, W_ / 2, 1748, 46, c='#e9c46a', seed=17, grit=0.3)
    flourish(ctx, W_ / 2, 1800, 0.85)
else:
    # right-hand panel for header + name
    vgrad(ctx, 0, 0, W_, 120, [(0, '#000000', 0.8), (1, '#000000', 0.0)])
    px, pw = 1230, 620
    fill_rrect(ctx, px, 80, pw, 920, 4, '#0b0704', 0.9)
    ctx.rectangle(px, 80, pw, 920)
    ctx.set_line_width(3)
    col(ctx, GOLD)
    ctx.stroke()
    words = header.split()
    mid = (len(words) + 1) // 2
    hs = min(fit(' '.join(words[:mid]), pw - 80, 150), fit(' '.join(words[mid:]), pw - 80, 150))
    dtext(ctx, ' '.join(words[:mid]), px + pw / 2, 210, hs, seed=7)
    dtext(ctx, ' '.join(words[mid:]), px + pw / 2, 210 + hs * 1.0, hs, seed=8)
    line(ctx, px + 40, 460, px + pw - 40, 460, 3, GOLD, cap=cairo.LINE_CAP_BUTT)
    ns = fit(name, pw - 70, 280)
    dtext(ctx, name, px + pw / 2, 650, ns, seed=13)
    if tagline != '-':
        dtext(ctx, tagline, px + pw / 2, 830, 46, c='#e9c46a', seed=17, grit=0.3)
    flourish(ctx, px + pw / 2, 920, 0.6)
deco_frame(ctx, W_, H_, 1.0)
surf.write_to_png('/tmp/_out.png')
Image.open('/tmp/_out.png').convert('RGB').save(out, quality=95, subsampling=0)
print('ok', out)
