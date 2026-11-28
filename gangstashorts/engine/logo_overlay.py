"""Add gold 'GANGSTASHORTS' arc lettering to square logo art. usage: python3 logo_overlay.py <art.png> <out_dir>"""
import sys, os, math, cairo
from PIL import Image
from engine import *
from thumb_cinematic import GOLD, GOLD_D
from channel_kit_lib import text_on_circle

art, OUT = sys.argv[1], sys.argv[2]
im = Image.open(art).convert('RGBA').resize((800, 800), Image.LANCZOS)
im.save('/tmp/_logo_art.png')
surf = cairo.ImageSurface.create_from_png('/tmp/_logo_art.png')
ctx = cairo.Context(surf)
c = 400
# dark arc band across the bottom so the name reads at any size
ctx.save()
ctx.arc(c, c, 372, 0.18 * PI, 0.82 * PI)
ctx.arc_negative(c, c, 296, 0.82 * PI, 0.18 * PI)
ctx.close_path()
col(ctx, '#0b0704', 0.86)
ctx.fill_preserve()
ctx.set_line_width(4)
col(ctx, GOLD)
ctx.stroke()
ctx.restore()
text_on_circle(ctx, 'GANGSTASHORTS', c, c, 334, 52, PI / 2, 1.75, bottom=True)
surf.write_to_png('/tmp/_logo_out.png')
o = Image.open('/tmp/_logo_out.png').convert('RGB')
o.save(os.path.join(OUT, 'gangstashorts_channel_logo_800x800.png'))
o.save(os.path.join(OUT, 'gangstashorts_channel_logo_800x800.jpg'), quality=95)
print('ok')
