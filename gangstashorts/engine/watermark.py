"""Animated watermark overlays (logo + 'gangstashorts' text) as looping RGBA clips.
usage: python3 watermark.py <logo.jpg> <out_dir>   -> wm_logo.mov, wm_text.mov (6 s loops, alpha)
Positions used by build_final.sh (WM=1): logo top-left at (162,158) 112x112; text bottom-right ending x=918, y=1474.
"""
import sys, os, math, subprocess
import cairo
from PIL import Image, ImageDraw

LOGO, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
FPS, DUR, S = 30, 6.0, 112
# circular crop of the emblem
im = Image.open(LOGO).convert('RGBA')
w, h = im.size
r = int(min(w, h) * 0.47)
cx, cy = w // 2, h // 2
im = im.crop((cx - r, cy - r, cx + r, cy + r)).resize((S, S), Image.LANCZOS)
mask = Image.new('L', (S, S), 0)
ImageDraw.Draw(mask).ellipse((1, 1, S - 2, S - 2), fill=255)
im.putalpha(mask)
im.save(os.path.join(OUT, 'wm_logo.png'))


def write(name, size, draw):
    W, H = size
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'qtrle', os.path.join(OUT, name)], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for f in range(int(DUR * FPS)):
        t = f / FPS
        ctx.save(); ctx.set_operator(cairo.OPERATOR_CLEAR); ctx.paint(); ctx.restore()
        draw(ctx, t)
        surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait()


logo_surf = cairo.ImageSurface.create_from_png(os.path.join(OUT, 'wm_logo.png'))


def d_logo(ctx, t):
    a = 0.70 + 0.15 * math.sin(2 * math.pi * t / DUR)
    ctx.set_source_surface(logo_surf, 0, 0)
    ctx.paint_with_alpha(a)
    # thin gold ring
    ctx.arc(S / 2, S / 2, S / 2 - 1.5, 0, 2 * math.pi)
    ctx.set_source_rgba(0.95, 0.76, 0.3, a)
    ctx.set_line_width(2.5)
    ctx.stroke()


def d_text(ctx, t):
    a = 0.48 + 0.12 * math.sin(2 * math.pi * t / DUR + 2.0)
    ctx.select_font_face('Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(26)
    txt = 'gangstashorts'
    ext = ctx.text_extents(txt)
    x = 300 - ext.x_advance - 6
    y = 34
    ctx.move_to(x + 2, y + 2); ctx.set_source_rgba(0, 0, 0, a * 0.8); ctx.show_text(txt)
    # soft shimmer sweep across the letters
    g = cairo.LinearGradient(x, 0, x + ext.x_advance, 0)
    sh = (t / DUR) % 1
    for st, c in ((0, (0.95, 0.76, 0.3)), (max(0, sh - 0.1), (0.95, 0.76, 0.3)), (sh, (1, 0.95, 0.75)), (min(1, sh + 0.1), (0.95, 0.76, 0.3)), (1, (0.95, 0.76, 0.3))):
        g.add_color_stop_rgba(st, *c, a)
    ctx.move_to(x, y); ctx.set_source(g); ctx.show_text(txt)


write('wm_logo.mov', (S, S), d_logo)
write('wm_text.mov', (300, 46), d_text)
print('ok', OUT)
