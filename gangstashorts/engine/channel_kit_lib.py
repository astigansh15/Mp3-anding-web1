import math, cairo
from engine import *
from thumb_cinematic import GOLD, GOLD_D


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


