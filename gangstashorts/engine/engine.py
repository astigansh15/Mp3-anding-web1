"""gangstashorts animation engine: flat-color HD vector drawing with cairo."""
import cairo, math, random, json

W, H = 1080, 1920
FPS = 30
PI = math.pi
FONT = "Inter"


# ---------------------------------------------------------------- color utils
def hx(c):
    if isinstance(c, tuple):
        return c[:3]
    c = c.lstrip('#')
    if len(c) == 3:
        c = ''.join(ch * 2 for ch in c)
    return tuple(int(c[i:i + 2], 16) / 255 for i in (0, 2, 4))


def col(ctx, c, a=1.0):
    r, g, b = hx(c)
    ctx.set_source_rgba(r, g, b, a)


def shade(c, f):
    r, g, b = hx(c)
    if f < 1:
        return (r * f, g * f, b * f)
    f = f - 1
    return (r + (1 - r) * f, g + (1 - g) * f, b + (1 - b) * f)


def mix(c1, c2, t):
    a, b = hx(c1), hx(c2)
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def lerp(a, b, t):
    return a + (b - a) * t


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(t):
    t = clamp(t)
    return t * t * (3 - 2 * t)


def ease_out_back(t):
    t = clamp(t)
    c1 = 1.70158
    c3 = c1 + 1
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2


# ---------------------------------------------------------------- primitives
def ellipse(ctx, cx, cy, rx, ry):
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(max(rx, 0.01), max(ry, 0.01))
    ctx.arc(0, 0, 1, 0, 2 * PI)
    ctx.restore()


def fill_ellipse(ctx, cx, cy, rx, ry, c, a=1.0):
    ellipse(ctx, cx, cy, rx, ry)
    col(ctx, c, a)
    ctx.fill()


def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -PI / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, PI / 2)
    ctx.arc(x + r, y + h - r, r, PI / 2, PI)
    ctx.arc(x + r, y + r, r, PI, 3 * PI / 2)
    ctx.close_path()


def fill_rrect(ctx, x, y, w, h, r, c, a=1.0):
    rrect(ctx, x, y, w, h, r)
    col(ctx, c, a)
    ctx.fill()


def rect(ctx, x, y, w, h, c, a=1.0):
    ctx.rectangle(x, y, w, h)
    col(ctx, c, a)
    ctx.fill()


def poly(ctx, pts, c=None, a=1.0, close=True):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    if close:
        ctx.close_path()
    if c is not None:
        col(ctx, c, a)
        ctx.fill()


def line(ctx, x0, y0, x1, y1, w, c, a=1.0, cap=cairo.LINE_CAP_ROUND):
    ctx.move_to(x0, y0)
    ctx.line_to(x1, y1)
    ctx.set_line_width(w)
    ctx.set_line_cap(cap)
    col(ctx, c, a)
    ctx.stroke()


def vgrad(ctx, x, y, w, h, stops):
    g = cairo.LinearGradient(x, y, x, y + h)
    for off, c, *a in stops:
        r, gg, b = hx(c)
        g.add_color_stop_rgba(off, r, gg, b, a[0] if a else 1)
    ctx.rectangle(x, y, w, h)
    ctx.set_source(g)
    ctx.fill()


def radial_glow(ctx, x, y, r, c, a=0.6):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    rr, gg, bb = hx(c)
    g.add_color_stop_rgba(0, rr, gg, bb, a)
    g.add_color_stop_rgba(1, rr, gg, bb, 0)
    ctx.arc(x, y, r, 0, 2 * PI)
    ctx.set_source(g)
    ctx.fill()


def star(ctx, cx, cy, r1, r2, n, rot, c, a=1.0):
    pts = []
    for i in range(2 * n):
        r = r1 if i % 2 == 0 else r2
        ang = rot + i * PI / n
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    poly(ctx, pts, c, a)


def sparkle(ctx, x, y, s, c='#ffffff', a=1.0):
    star(ctx, x, y, s, s * 0.22, 4, 0, c, a)


# ---------------------------------------------------------------- face/text overlap audit
FACE_BOXES = []      # device-space face rectangles drawn this frame
TEXT_HITS = []       # (text, face_box) overlaps found this frame
AUDIT = {'on': False}
# cross-platform safe box for text & faces (TikTok, Facebook Reels, YouTube Shorts) on a 1080x1920 frame
SAFE_BOX = (158, 250, 922, 1510)
SAFE_HITS = []


def _dev_box(ctx, x0, y0, x1, y1):
    pts = [ctx.user_to_device(x, y) for x, y in ((x0, y0), (x1, y0), (x0, y1), (x1, y1))]
    xs = [p_[0] for p_ in pts]; ys = [p_[1] for p_ in pts]
    return (min(xs), min(ys), max(xs), max(ys))


def _overlap(a, b):
    ix = min(a[2], b[2]) - max(a[0], b[0])
    iy = min(a[3], b[3]) - max(a[1], b[1])
    return ix > 0 and iy > 0 and ix * iy > 0.12 * (b[2] - b[0]) * (b[3] - b[1])


# ---------------------------------------------------------------- text
def set_font(ctx, size, bold=True, family=FONT):
    ctx.select_font_face(family, cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)


def text_w(ctx, s, size, bold=True):
    set_font(ctx, size, bold)
    return ctx.text_extents(s).x_advance


def text(ctx, s, x, y, size, c='#ffffff', align='center', bold=True, outline=None,
         ow=6, a=1.0, shadow=False, family=FONT):
    set_font(ctx, size, bold, family)
    ext = ctx.text_extents(s)
    if AUDIT['on'] and FACE_BOXES:
        xa = x - ext.x_advance / 2 if align == 'center' else (x - ext.x_advance if align == 'right' else x)
        tb = _dev_box(ctx, xa, y - size * 0.5, xa + ext.x_advance, y + size * 0.5)
        if tb[0] < SAFE_BOX[0] - 2 or tb[1] < SAFE_BOX[1] - 2 or tb[2] > SAFE_BOX[2] + 2 or tb[3] > SAFE_BOX[3] + 2:
            SAFE_HITS.append(s)
        for fb in FACE_BOXES:
            if _overlap(tb, fb):
                TEXT_HITS.append((s, tuple(round(v) for v in fb)))
                break
    if align == 'center':
        x0 = x - ext.x_advance / 2
    elif align == 'right':
        x0 = x - ext.x_advance
    else:
        x0 = x
    y0 = y + size * 0.36
    if shadow:
        ctx.move_to(x0 + 4, y0 + 5)
        ctx.text_path(s)
        col(ctx, '#000000', 0.55 * a)
        ctx.fill()
    ctx.move_to(x0, y0)
    ctx.text_path(s)
    if outline:
        ctx.set_line_width(ow)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        col(ctx, outline, a)
        ctx.stroke_preserve()
    col(ctx, c, a)
    ctx.fill()
    return ext.x_advance


def fit_size(ctx, s, maxw, size):
    while size > 10 and text_w(ctx, s, size) > maxw:
        size -= 2
    return size


# ---------------------------------------------------------------- people
SKIN_TONES = ['#f1c9a5', '#e0ac8a', '#c68a62', '#a86b45', '#8d5524', '#6b3e26', '#4f2c1d', '#3b2219']
HAIR_COLORS = ['#141010', '#2b1d14', '#4a2f1c', '#6b4a2b', '#a87b4f', '#d8b37a', '#8a8a8a']


def limb_pts(x, y, a, L):
    return x + math.sin(a) * L, y + math.cos(a) * L


POSES = {}


def pose_for(action, t, phase, facing_dir):
    """Return (arms: uL,fL,uR,fR), (legs: tL,sL,tR,sR), bob, extra dict."""
    s = math.sin
    w = t * 2 * PI + phase
    fd = facing_dir if facing_dir != 0 else 1
    ex = {}
    bob = 0.0
    if action == 'stand':
        br = 0.03 * s(w * 0.4)
        arms = (-0.12 - br, -0.06, 0.12 + br, 0.06)
        legs = (-0.07, -0.05, 0.07, 0.05)
        bob = 0.4 * s(w * 0.4)
    elif action == 'idle_talk':
        g = 0.25 * (0.5 + 0.5 * s(w * 0.8))
        if fd > 0:
            arms = (-0.12, -0.06, 0.5 + g, 1.8 + g)
        else:
            arms = (-0.5 - g, -1.8 - g, 0.12, 0.06)
        legs = (-0.07, -0.05, 0.07, 0.05)
        bob = 0.4 * s(w * 0.4)
    elif action == 'walk':
        sw = 0.38 * s(w * 1.6)
        arms = (-0.08 - sw * 0.8 * fd * 0 - 0.3 * sw, -0.15 - 0.3 * sw,
                0.08 + 0.3 * sw, 0.15 + 0.3 * sw)
        k1 = max(0, -s(w * 1.6)) * 0.5
        k2 = max(0, s(w * 1.6)) * 0.5
        legs = (fd * sw - 0.03, fd * (sw - k1 * 1.2) - 0.03, -fd * sw + 0.03, -fd * (sw + k2 * 1.2 * -1) + 0.03)
        legs = (fd * sw - 0.03, fd * sw - fd * k1 - 0.03, -fd * sw + 0.03, -fd * sw - fd * k2 + 0.03)
        bob = 1.5 * abs(s(w * 1.6))
    elif action == 'cheer':
        p = 0.22 * s(w * 2)
        arms = (-2.6 - p, -2.95 - p, 2.6 + p, 2.95 + p)
        legs = (-0.08, -0.06, 0.08, 0.06)
        bob = 2.5 * abs(s(w * 2))
    elif action == 'cheer_one':
        p = 0.25 * s(w * 2)
        arms = (-0.15, -0.1, 2.5 + p, 2.9 + p)
        legs = (-0.08, -0.06, 0.08, 0.06)
        bob = 1.8 * abs(s(w * 2))
    elif action == 'clap':
        p = 0.25 * (0.5 + 0.5 * s(w * 3))
        arms = (-0.35, 1.7 + p, 0.35, -1.7 - p)
        legs = (-0.07, -0.05, 0.07, 0.05)
        bob = 1.0 * abs(s(w * 3))
    elif action == 'dance':
        p = s(w * 2)
        arms = (-0.9 - 0.4 * p, -2.2 - 0.5 * p, 0.9 - 0.4 * p, 2.2 - 0.5 * p)
        legs = (-0.15 + 0.12 * p, -0.05 + 0.12 * p, 0.15 + 0.12 * p, 0.05 + 0.12 * p)
        bob = 4 * abs(p)
    elif action == 'guard':
        p = 0.08 * s(w * 2.4)
        if fd > 0:
            arms = (0.55 + p, 2.75, 0.85 - p, 2.85)
        else:
            arms = (-0.85 + p, -2.85, -0.55 - p, -2.75)
        legs = (-0.22, -0.1, 0.22, 0.1)
        bob = 2 * abs(s(w * 2.4))
    elif action == 'punch':
        # jab cycle
        c = (t * 1.7 + phase) % 1.0
        ext = math.sin(clamp(c / 0.35) * PI) if c < 0.35 else 0
        if fd > 0:
            arms = (0.55, 2.75, lerp(0.85, 1.55, ext), lerp(2.85, 1.57, ext))
        else:
            arms = (lerp(-0.85, -1.55, ext), lerp(-2.85, -1.57, ext), -0.55, -2.75)
        legs = (-0.22, -0.1, 0.22, 0.1)
        bob = 2 * abs(s(w * 2.4))
    elif action == 'victory':
        p = 0.12 * s(w * 2)
        arms = (-2.55 - p, -2.9 - p, 2.55 + p, 2.9 + p)
        legs = (-0.16, -0.1, 0.16, 0.1)
        bob = 3 * abs(s(w * 2))
    elif action == 'push':
        p = 0.12 * s(w * 2)
        if fd > 0:
            arms = (1.25 + p, 1.45 + p, 1.4 + p, 1.62 + p)
        else:
            arms = (-1.4 - p, -1.62 - p, -1.25 - p, -1.45 - p)
        legs = (-0.25 * fd, -0.15 * fd, 0.2 * fd, 0.3 * fd)
        legs = (-0.2, -0.15, 0.25, 0.1) if fd > 0 else (-0.25, -0.1, 0.2, 0.15)
        bob = 1.0
    elif action == 'point':
        p = 0.05 * s(w * 2)
        if fd > 0:
            arms = (-0.12, -0.06, 1.45 + p, 1.55 + p)
        else:
            arms = (-1.45 - p, -1.55 - p, 0.12, 0.06)
        legs = (-0.08, -0.06, 0.08, 0.06)
    elif action == 'hands_up':
        p = 0.1 * s(w * 3)
        arms = (-1.5 - p, -2.9, 1.5 + p, 2.9)
        legs = (-0.12, -0.06, 0.12, 0.06)
        bob = 1.5 * abs(s(w * 3))
    elif action == 'stumble':
        p = 0.12 * s(w * 3)
        arms = (-1.7 - p, -2.6, 1.9 + p, 2.7)
        legs = (0.25 * fd, 0.15 * fd, -0.05 * fd, -0.25 * fd) if True else None
        bob = 1.5
    elif action == 'candle':
        f = 0.02 * s(w * 0.5)
        if fd >= 0:
            arms = (-0.12, -0.06, 0.25 + f, -2.55)
        else:
            arms = (-0.25 - f, 2.55, 0.12, 0.06)
        legs = (-0.06, -0.04, 0.06, 0.04)
        bob = 0.4 * s(w * 0.4)
        ex['candle_hand'] = 'R' if fd >= 0 else 'L'
    elif action == 'sign':
        p = 0.06 * s(w)
        arms = (-2.75 - p, -3.05, 2.75 + p, 3.05)
        legs = (-0.07, -0.05, 0.07, 0.05)
        bob = 1.0 * abs(s(w))
        ex['sign'] = True
    elif action == 'comfort':
        if fd > 0:
            arms = (-0.12, -0.06, 1.2, 1.9)
        else:
            arms = (-1.2, -1.9, 0.12, 0.06)
        legs = (-0.06, -0.04, 0.06, 0.04)
        bob = 0.4 * s(w * 0.4)
    elif action == 'desk':
        p = 0.05 * s(w * 0.6)
        arms = (-0.25, 1.5 + p, 0.25, -1.5 - p)
        legs = (-0.06, -0.04, 0.06, 0.04)
    elif action == 'gavel':
        c = (t * 1.2 + phase) % 1.0
        up = 1 - ease(c / 0.5) if c < 0.5 else ease((c - 0.5) / 0.5)
        arms = (-0.25, 1.5, lerp(1.0, 2.6, up), lerp(1.7, 3.0, up))
        legs = (-0.06, -0.04, 0.06, 0.04)
        ex['gavel'] = True
    elif action == 'gavel_once':
        c = t - phase  # seconds relative to strike moment
        if c < -0.3:
            up = 1.0
        elif c < 0:
            up = 1 - ease((c + 0.3) / 0.3)
        elif c < 0.5:
            up = 0.0
        else:
            up = ease((c - 0.5) / 0.6) * 0.5
        arms = (-0.25, 1.5, lerp(1.0, 2.6, up), lerp(1.7, 3.0, up))
        legs = (-0.06, -0.04, 0.06, 0.04)
        ex['gavel'] = True
    elif action == 'phone':
        p = 0.04 * s(w * 0.7)
        arms = (-0.32, 2.05 + p, 0.32, -2.05 - p)
        legs = (-0.06, -0.04, 0.06, 0.04)
        bob = 0.4 * s(w * 0.4)
        ex['phone'] = True
    elif action == 'pole':
        p = 0.05 * s(w * 0.5)
        arms = (-0.32, 2.05 + p, 2.75 + p, 3.05 + p)
        legs = (-0.08, -0.05, 0.08, 0.05)
        bob = 0.6 * s(w * 0.5)
        ex['phone1'] = True
    elif action == 'write':
        p = 0.12 * s(w * 3)
        arms = (-0.45, 1.6, 0.6 + p * 0.3, -1.4 + p)
        legs = (-0.06, -0.04, 0.06, 0.04)
        ex['pen'] = True
    elif action == 'hip':
        p = 0.03 * s(w * 0.5)
        arms = (-0.75 - p, 1.05, 0.14, 0.06)
        legs = (-0.02, 0.06, 0.1, 0.04)
        bob = 0.3 * s(w * 0.4)
    elif action == 'power':
        arms = (-0.22, -0.1, 0.22, 0.1)
        legs = (-0.14, -0.1, 0.14, 0.1)
    elif action == 'flinch':
        arms = (-1.0, -2.4, 1.0, 2.4)
        legs = (-0.12, -0.02, 0.12, 0.02)
        bob = -1.5
    elif action == 'clutch':
        arms = (-0.35, 2.25, 0.35, -2.25)
        legs = (-0.1, 0.25, 0.1, -0.25)
        bob = -4.0
    elif action == 'slump':
        arms = (-0.25, 0.2, 0.25, -0.2)
        legs = (-0.25, 0.4, 0.25, -0.4)
        bob = -9.0
    elif action == 'mic':
        p = 0.2 * s(w * 2)
        arms = (-0.6 - p, -2.5, 0.3, 2.7)
        legs = (-0.1, -0.05, 0.1, 0.05)
        bob = 2 * abs(s(w * 2))
        ex['mic'] = True
    elif action == 'shrug':
        arms = (-0.5, 0.5, 0.5, -0.5)
        legs = (-0.07, -0.05, 0.07, 0.05)
    else:
        arms = (-0.12, -0.06, 0.12, 0.06)
        legs = (-0.07, -0.05, 0.07, 0.05)
    return arms, legs, bob, ex


def draw_limb(ctx, x, y, a1, l1, a2, l2, w, c1, c2, cend=None, endr=None):
    """Two segments; first color c1 width w, second color c2."""
    x1, y1 = limb_pts(x, y, a1, l1)
    x2, y2 = limb_pts(x1, y1, a2, l2)
    line(ctx, x, y, x1, y1, w, c1)
    line(ctx, x1, y1, x2, y2, w * 0.86, c2)
    return (x1, y1), (x2, y2)



OUTLINE = '#1a1216'


def _seg(ctx, x0, y0, x1, y1, w0, w1):
    """Path for a tapered capsule from (x0,y0) width w0 to (x1,y1) width w1."""
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy) or 0.001
    nx, ny = -dy / L, dx / L
    a = math.atan2(dy, dx)
    ctx.new_sub_path()
    ctx.arc(x1, y1, w1 / 2, a - PI / 2, a + PI / 2)
    ctx.arc(x0, y0, w0 / 2, a + PI / 2, a + 3 * PI / 2)
    ctx.close_path()


def _limb_texture(ctx, pts, ws, c, ow, tex):
    ctx.save()
    for i in range(len(pts) - 1):
        _seg(ctx, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], ws[i], ws[i + 1])
    ctx.clip()
    xs = [p_[0] for p_ in pts]; ys = [p_[1] for p_ in pts]
    x0, x1 = min(xs) - max(ws), max(xs) + max(ws)
    y0, y1 = min(ys) - max(ws), max(ys) + max(ws)
    sp = max(2.0, ow * 1.8)
    if tex == 'denim':
        k = x0 - (y1 - y0)
        while k < x1:
            line(ctx, k, y1, k + (y1 - y0), y0, max(0.5, ow * 0.35), shade(c, 0.78), 0.55)
            k += sp
        # faded knee
        if len(pts) >= 3:
            kx, ky = pts[len(pts) // 2]
            fill_ellipse(ctx, kx, ky, ws[len(ws) // 2] * 0.35, ws[len(ws) // 2] * 0.7, shade(c, 1.35), 0.35)
    elif tex == 'wool':
        k = x0
        while k < x1:
            line(ctx, k, y0, k, y1, max(0.4, ow * 0.25), shade(c, 1.25), 0.25)
            k += sp * 1.6
    elif tex in ('leather', 'satin', 'track'):
        a, b = pts[0], pts[-1]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        off = ws[0] * 0.22
        line(ctx, a[0] + nx * off, a[1] + ny * off, b[0] + nx * off, b[1] + ny * off, ws[-1] * 0.22,
             '#ffffff', 0.22 if tex != 'track' else 0.0)
    ctx.restore()
    if tex == 'denim':
        # orange outer seam stitching
        a, b = pts[0], pts[-1]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        ctx.move_to(a[0] + nx * ws[0] * 0.38, a[1] + ny * ws[0] * 0.38)
        ctx.line_to(b[0] + nx * ws[-1] * 0.38, b[1] + ny * ws[-1] * 0.38)
        ctx.set_line_width(max(0.5, ow * 0.4))
        ctx.set_dash([sp * 0.8, sp * 0.6])
        col(ctx, '#d98a2b', 0.85)
        ctx.stroke()
        ctx.set_dash([])
    if tex == 'track':
        a, b = pts[0], pts[-1]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        for off in (0.32, 0.42):
            line(ctx, a[0] + nx * ws[0] * off, a[1] + ny * ws[0] * off, b[0] + nx * ws[-1] * off, b[1] + ny * ws[-1] * off,
                 max(0.8, ow * 0.6), '#ffffff', 0.95)


def chain(ctx, pts, ws, c, ow, outline=True, tex=None):
    """Tapered limb through points with widths, outlined then filled."""
    if outline and ow > 0:
        for i in range(len(pts) - 1):
            _seg(ctx, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], ws[i] + 2 * ow, ws[i + 1] + 2 * ow)
        col(ctx, OUTLINE)
        ctx.fill()
    for i in range(len(pts) - 1):
        _seg(ctx, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], ws[i], ws[i + 1])
    col(ctx, c)
    ctx.fill()
    if tex:
        _limb_texture(ctx, pts, ws, c, ow, tex)


def along(p0, p1, f):
    return (p0[0] + (p1[0] - p0[0]) * f, p0[1] + (p1[1] - p0[1]) * f)


def draw_hand(ctx, wx, wy, ang, lw, skin, ow, open_=False):
    """Hand at wrist (wx,wy) pointing along angle ang (0=down, engine convention)."""
    dx, dy = math.sin(ang), math.cos(ang)
    px, py = -dy, dx
    hl = lw * 1.25
    pcx, pcy = wx + dx * hl * 0.42, wy + dy * hl * 0.42
    fw = lw * 0.19
    parts = []
    for k in range(4):
        off = (k - 1.5) * fw * 1.05
        bx, by = pcx + dx * hl * 0.3 + px * off, pcy + dy * hl * 0.3 + py * off
        flen = hl * (0.42 if k in (1, 2) else 0.36)
        curl = 0.25 if not open_ else 0.0
        ex_, ey_ = bx + (dx * math.cos(curl) + px * 0) * flen, by + dy * flen
        parts.append((bx, by, ex_, ey_, fw, fw * 0.85))
    # thumb
    tbx, tby = pcx + px * lw * 0.32, pcy + py * lw * 0.32
    parts.append((tbx, tby, tbx + px * hl * 0.25 + dx * hl * 0.22, tby + py * hl * 0.25 + dy * hl * 0.22, fw * 1.15, fw))
    # outline pass
    for (a, b, c_, d, w0, w1) in parts:
        _seg(ctx, a, b, c_, d, w0 + 2 * ow, w1 + 2 * ow)
    ctx.save()
    ctx.translate(pcx, pcy)
    ctx.rotate(math.atan2(dy, dx))
    ctx.scale(hl * 0.36 + ow, lw * 0.36 + ow)
    ctx.arc(0, 0, 1, 0, 2 * PI)
    ctx.restore()
    col(ctx, OUTLINE)
    ctx.fill()
    for (a, b, c_, d, w0, w1) in parts:
        _seg(ctx, a, b, c_, d, w0, w1)
    ctx.save()
    ctx.translate(pcx, pcy)
    ctx.rotate(math.atan2(dy, dx))
    ctx.scale(hl * 0.36, lw * 0.36)
    ctx.arc(0, 0, 1, 0, 2 * PI)
    ctx.restore()
    col(ctx, skin)
    ctx.fill()
    # knuckle crease
    line(ctx, pcx + dx * hl * 0.22 - px * lw * 0.2, pcy + dy * hl * 0.22 - py * lw * 0.2,
         pcx + dx * hl * 0.22 + px * lw * 0.2, pcy + dy * hl * 0.22 + py * lw * 0.2, max(0.6, ow * 0.5), shade(skin, 0.7), 0.7)
    return pcx + dx * hl * 0.3, pcy + dy * hl * 0.3


def draw_shoe(ctx, fx, fy, u, fd, side, color, sole, ow, back=False, heels=False):
    """Sneaker at ankle point (fx, fy) resting on ground fy+~1u. fd: facing -1/0/1."""
    if heels:
        ctx.save()
        ctx.translate(fx, fy)
        d = side * 0.3
        poly(ctx, [(-1.6 * u + d * u - ow, -1 * u), (1.6 * u + d * u + ow, -1 * u), (0.9 * u + d * u + ow, 2.2 * u + ow),
                   (-0.9 * u + d * u - ow, 2.2 * u + ow)], OUTLINE)
        poly(ctx, [(-1.6 * u + d * u, -1 * u), (1.6 * u + d * u, -1 * u), (0.9 * u + d * u, 2.2 * u), (-0.9 * u + d * u, 2.2 * u)], color)
        line(ctx, side * 1.4 * u, 0, side * 1.6 * u, 2.4 * u, 0.7 * u, OUTLINE)
        ctx.restore()
        return
    ctx.save()
    ctx.translate(fx, fy + 0.6 * u)
    if fd != 0 and not back:
        ctx.scale(fd, 1)
        L = 11 * u
        upper = [(-0.32 * L, -0.2 * u), (-0.33 * L, -3.0 * u), (-0.22 * L, -4.6 * u), (-0.02 * L, -4.4 * u),
                 (0.12 * L, -4.0 * u), (0.45 * L, -2.6 * u), (0.64 * L, -1.6 * u), (0.66 * L, -0.2 * u)]
        def upath(o=0):
            ctx.move_to(upper[0][0] - o, upper[0][1] + o)
            ctx.line_to(upper[1][0] - o, upper[1][1])
            ctx.curve_to(upper[1][0] - o, upper[2][1] - o, upper[2][0], upper[2][1] - o, upper[2][0], upper[2][1] - o)
            ctx.line_to(upper[3][0], upper[3][1] - o)
            ctx.line_to(upper[4][0], upper[4][1] - o)
            ctx.curve_to(upper[5][0], upper[5][1] - o, upper[6][0] + o, upper[6][1] - o, upper[7][0] + o, upper[7][1])
            ctx.close_path()
        upath(ow)
        col(ctx, OUTLINE)
        ctx.fill()
        upath()
        col(ctx, color)
        ctx.fill()
        # toe cap & heel tab
        ctx.move_to(0.42 * L, -0.2 * u)
        ctx.curve_to(0.42 * L, -2.2 * u, 0.6 * L, -1.9 * u, 0.66 * L, -0.4 * u)
        ctx.close_path()
        col(ctx, shade(color, 0.85))
        ctx.fill()
        fill_rrect(ctx, -0.35 * L, -4.2 * u, 0.08 * L, 2.4 * u, 0.4 * u, shade(color, 0.7))
        # side stripe
        ctx.move_to(-0.18 * L, -1.4 * u)
        ctx.curve_to(0.02 * L, -1.1 * u, 0.2 * L, -2.6 * u, 0.36 * L, -3.0 * u)
        ctx.set_line_width(0.9 * u)
        col(ctx, sole if sole != color else '#ffffff', 0.9)
        ctx.stroke()
        # laces
        for k in range(3):
            lx = 0.05 * L + k * 0.11 * L
            ly = -4.0 * u + k * 0.55 * u
            line(ctx, lx - 0.04 * L, ly - 0.2 * u, lx + 0.04 * L, ly + 0.3 * u, 0.45 * u, '#ffffff', 0.95)
        # sole
        fill_rrect(ctx, -0.36 * L - ow, -0.6 * u - ow, L * 1.04 + 2 * ow, 1.9 * u + 2 * ow, 0.9 * u, OUTLINE)
        fill_rrect(ctx, -0.36 * L, -0.6 * u, L * 1.04, 1.9 * u, 0.9 * u, sole)
        for k in range(7):
            line(ctx, -0.3 * L + k * 0.14 * L, 0.9 * u, -0.27 * L + k * 0.14 * L, 1.2 * u, 0.3 * u, OUTLINE, 0.5)
    else:
        sx = side * 0.6 * u
        wdt = 6.2 * u
        fill_rrect(ctx, sx - wdt / 2 - ow, -4.6 * u - ow, wdt + 2 * ow, 5.6 * u + 2 * ow, 2.6 * u, OUTLINE)
        fill_rrect(ctx, sx - wdt / 2, -4.6 * u, wdt, 5.6 * u, 2.6 * u, color)
        if not back:
            # toe box highlight, tongue, laces
            fill_ellipse(ctx, sx, -1.6 * u, wdt * 0.38, 1.4 * u, shade(color, 1.12))
            fill_rrect(ctx, sx - 1.1 * u, -5.4 * u, 2.2 * u, 2.4 * u, 0.6 * u, shade(color, 0.85))
            for k in range(3):
                yy = -4.4 * u + k * 0.9 * u
                line(ctx, sx - 1.2 * u, yy, sx + 1.2 * u, yy + 0.4 * u, 0.4 * u, '#ffffff', 0.95)
                line(ctx, sx + 1.2 * u, yy, sx - 1.2 * u, yy + 0.4 * u, 0.4 * u, '#ffffff', 0.95)
        else:
            fill_rrect(ctx, sx - 1.2 * u, -4.8 * u, 2.4 * u, 2.6 * u, 0.6 * u, shade(color, 0.7))
        fill_rrect(ctx, sx - wdt / 2 - 0.3 * u - ow, 0.0 - ow, wdt + 0.6 * u + 2 * ow, 1.6 * u + 2 * ow, 0.7 * u, OUTLINE)
        fill_rrect(ctx, sx - wdt / 2 - 0.3 * u, 0.0, wdt + 0.6 * u, 1.6 * u, 0.7 * u, sole)
    ctx.restore()


class Person:
    def __init__(self, skin, hair='short', hair_color='#141010', facial=None,
                 eye='#3b2314', build=1.0, female=False, lashes=False,
                 earrings=None, glasses=False, brow=1.0, lips=None, beard_color=None,
                 age=0):
        self.skin = skin
        self.hair = hair
        self.hair_color = hair_color
        self.facial = facial
        self.eye = eye
        self.build = build
        self.female = female
        self.lashes = lashes or female
        self.earrings = earrings
        self.glasses = glasses
        self.brow = brow
        self.lips = lips or mix(shade(skin, 0.72), '#9a4a50', 0.35)
        self.beard_color = beard_color or hair_color
        self.age = age


def outfit(shirt='#ffffff', pants='#1f2a44', shoes='#e63946', jacket=None, hat=None,
           chain=None, pendant=None, tag=None, watch=False, sleeves='short', dress=None,
           sole='#ffffff', stripe=None, tie=None, trunks=None, gloves=None, shirtless=False,
           collar=False, jersey=None, sock=None):
    return dict(shirt=shirt, pants=pants, shoes=shoes, jacket=jacket, hat=hat, chain=chain,
                pendant=pendant, tag=tag, watch=watch, sleeves=sleeves, dress=dress, sole=sole,
                stripe=stripe, tie=tie, trunks=trunks, gloves=gloves, shirtless=shirtless,
                collar=collar, jersey=jersey, sock=sock)


def draw_person(ctx, P, O, x, y, h, facing='front', t=0.0, action='stand', expr='neutral',
                phase=0.0, rot=0.0, upper_only=False, gaze=None, blink_seed=None, talk=False,
                sign_text=None, alpha=1.0):
    """x,y = feet center. h = full height in px. facing: front/back/l/r (3/4 views)."""
    ctx.save()
    ctx.translate(x, y)
    if rot:
        ctx.rotate(rot)
    u = h / 100.0
    bw = P.build
    fdir = {'front': 0, 'back': 0, 'l': -1, 'r': 1}[facing]
    back = facing == 'back'
    arms, legs, bob, ex = pose_for(action, t, phase, fdir)
    if back:
        # mirror arm semantics for back view are symmetric enough
        pass
    by = -bob * u * 0.4
    hip_y = -47 * u + by
    sh_y = -80 * u + by
    neck_y = -83 * u + by
    head_cy = -91.5 * u + by
    head_rx = 8.2 * u * (1.0 + (bw - 1) * 0.15)
    head_ry = 9.6 * u * (1.0 + (bw - 1) * 0.1)
    shw = 11.5 * u * bw
    hipw = 8.6 * u * (1 + (bw - 1) * 0.8)
    if P.female:
        shw *= 0.9
        hipw *= 1.08
    limb_w = 5.2 * u * (1 + (bw - 1) * 0.6)
    leg_w = 6.3 * u * (1 + (bw - 1) * 0.6)
    skin = P.skin
    skin_d = shade(skin, 0.8)
    fit = O.get('fit', 'regular')
    if (O['tie'] or O['dress'] or O['trunks']) and fit == 'baggy':
        fit = 'regular'
    pf = {'baggy': 1.32, 'regular': 1.0, 'slim': 0.86}[fit]
    tf = {'baggy': 2.2 * u, 'regular': 0.0, 'slim': -0.5 * u}[fit]
    hem_drop = {'baggy': 6.5 * u, 'regular': 0.0, 'slim': 0.0}[fit]
    sleeve_c = O['jacket'] if O['jacket'] else O['shirt']
    if O['shirtless']:
        sleeve_c = skin

    # ---------------------------------------------------- hair behind head
    if P.hair == 'long_sidepart' and not upper_only or P.hair == 'long_sidepart':
        hc = P.hair_color
        sway = math.sin(t * 2.2 + phase) * 1.2 * u
        L = 36 * u
        top = head_cy - head_ry * 0.75
        ctx.move_to(-head_rx * 1.08, top)
        ctx.curve_to(-head_rx * 1.55, top + L * 0.35, -head_rx * 1.75 + sway, top + L * 0.8, -head_rx * 1.45 + sway, top + L)
        for k in range(6):
            xx = -head_rx * 1.45 + (k + 1) * head_rx * 2.9 / 6 + sway
            ctx.line_to(xx - head_rx * 0.24, top + L - (2.2 * u if k % 2 == 0 else 0.5 * u))
        ctx.curve_to(head_rx * 1.75 + sway, top + L * 0.8, head_rx * 1.55, top + L * 0.35, head_rx * 1.08, top)
        ctx.close_path()
        col(ctx, hc)
        ctx.fill_preserve()
        ctx.set_line_width(max(1.0, 0.5 * u) * 1.4)
        col(ctx, OUTLINE)
        ctx.stroke()
        for k in range(5):
            xx = -head_rx * 0.9 + k * head_rx * 0.45
            ctx.move_to(xx, top + 6 * u)
            ctx.curve_to(xx - u + sway * 0.5, top + L * 0.5, xx + u + sway, top + L * 0.75, xx + sway, top + L - 3 * u)
            ctx.set_line_width(0.5 * u)
            col(ctx, shade(hc, 1.9), 0.35)
            ctx.stroke()
    if P.hair in ('long', 'locs', 'braids_long'):
        hc = P.hair_color
        L = 26 * u if P.hair == 'long' else 30 * u
        ctx.save()
        rrect(ctx, -head_rx * 1.18, head_cy - head_ry * 0.6, head_rx * 2.36, L, head_rx * 0.9)
        col(ctx, hc)
        ctx.fill()
        if P.hair in ('locs', 'braids_long'):
            for i in range(9):
                xx = -head_rx * 1.05 + i * head_rx * 2.1 / 8
                line(ctx, xx, head_cy, xx + math.sin(t * 2 + i) * u * 0.6, head_cy + L - 2 * u,
                     1.8 * u, shade(hc, 0.75))
        ctx.restore()
    if P.hair == 'afro':
        fill_ellipse(ctx, 0, head_cy - head_ry * 0.25, head_rx * 1.55, head_ry * 1.3, P.hair_color)

    # ---------------------------------------------------- legs
    ow = max(1.0, 0.5 * u)
    if not upper_only:
        tL, sL, tR, sR = legs
        thigh = 24 * u
        shin = 23 * u
        pc = O['pants']
        for side, ta, sa in ((-1, tL, sL), (1, tR, sR)):
            H_ = (side * hipw * 0.52, hip_y)
            K_ = limb_pts(H_[0], H_[1], ta, thigh)
            A_ = limb_pts(K_[0], K_[1], sa, shin)
            C_ = along(K_, A_, 0.38)
            if O['trunks'] or O['dress']:
                # bare legs: thigh, knee, calf muscle, ankle
                chain(ctx, [H_, along(H_, K_, 0.4), K_, C_, A_], [leg_w * 1.2, leg_w * 1.18, leg_w * 0.82, leg_w * 1.0, leg_w * 0.55], skin, ow)
                kx, ky = K_
                ctx.arc(kx, ky, leg_w * 0.25, 0.2 * PI, 0.8 * PI)
                ctx.set_line_width(max(0.6, ow * 0.6))
                col(ctx, shade(skin, 0.7), 0.7)
                ctx.stroke()
                if O['sock']:
                    chain(ctx, [along(K_, A_, 0.72), A_], [leg_w * 0.72, leg_w * 0.62], O['sock'], ow)
            else:
                hem = along(K_, A_, 0.98 if fit == 'baggy' else (0.9 if fit == 'regular' else 0.88))
                # ankle (sock / skin) below hem
                chain(ctx, [hem, A_], [leg_w * 0.6, leg_w * 0.56], O['sock'] or shade(skin, 0.9), ow)
                chain(ctx, [H_, along(H_, K_, 0.4), K_, along(K_, hem, 0.35), hem], [leg_w * pf * (1.3 if P.female else 1.26), leg_w * pf * (1.24 if P.female else 1.2), leg_w * pf * 0.94, leg_w * pf * (1.06 if not P.female else 1.0), leg_w * (1.5 if fit == 'baggy' else 0.9 * pf)], pc, ow, tex=O.get('tex', {}).get('pants'))
                # crease, knee folds, hem line
                m1 = along(H_, K_, 0.35)
                line(ctx, m1[0], m1[1], hem[0], hem[1], max(0.6, ow * 0.5), shade(pc, 0.72), 0.8)
                bend = abs(sa - ta)
                for k in range(2 if bend > 0.12 else 1):
                    kk = along(H_, K_, 0.92 + k * 0.06)
                    dx_, dy_ = math.cos(ta), -math.sin(ta)
                    line(ctx, kk[0] - dx_ * leg_w * 0.35, kk[1] - dy_ * leg_w * 0.35, kk[0] + dx_ * leg_w * 0.25,
                         kk[1] + dy_ * leg_w * 0.25 + 0.4 * u, max(0.6, ow * 0.5), shade(pc, 0.65), 0.7)
                if fit == 'baggy':
                    for kf in range(3):
                        q = along(K_, hem, 0.72 + kf * 0.09)
                        ctx.move_to(q[0] - leg_w * 0.62, q[1])
                        ctx.curve_to(q[0] - leg_w * 0.2, q[1] + 1.4 * u, q[0] + leg_w * 0.2, q[1] - 1.2 * u, q[0] + leg_w * 0.62, q[1] + 0.4 * u)
                        ctx.set_line_width(max(0.6, ow * 0.6))
                        col(ctx, shade(pc, 0.62), 0.85)
                        ctx.stroke()
                hx2, hy2 = hem
                dx_, dy_ = math.cos(sa), -math.sin(sa)
                line(ctx, hx2 - dx_ * leg_w * 0.5, hy2 - dy_ * leg_w * 0.5, hx2 + dx_ * leg_w * 0.5,
                     hy2 + dy_ * leg_w * 0.5, max(0.8, ow * 0.7), shade(pc, 0.6))
            fd_ = fdir
            draw_shoe(ctx, A_[0], A_[1], u, fd_, side, O['shoes'], O['sole'], ow, back=back, heels=O.get('heels', False))
        # pockets / fly on pants (front)
        if not O['trunks'] and not O['dress'] and not back:
            line(ctx, 0, hip_y + 1 * u, 0, hip_y + 7 * u, max(0.6, ow * 0.5), shade(pc, 0.65), 0.8)
            for k in (-1, 1):
                ctx.move_to(k * hipw * 0.95, hip_y + 1.2 * u)
                ctx.curve_to(k * hipw * 0.85, hip_y + 4 * u, k * hipw * 0.6, hip_y + 4.5 * u, k * hipw * 0.45, hip_y + 1.2 * u)
                ctx.set_line_width(max(0.6, ow * 0.5))
                col(ctx, shade(pc, 0.65), 0.8)
                ctx.stroke()

    # ---------------------------------------------------- torso
    def torso_path(extra=0):
        """Curved torso: sloped shoulders, chest/back, waist taper, hips (body type aware)."""
        e = extra + (tf if not O['shirtless'] else 0)
        waist_y = sh_y + (hip_y - sh_y) * 0.64
        if P.female:
            sw_, ww, hw = shw * 0.98, hipw * 0.7, hipw * 1.18
        elif bw < 1.08:
            sw_, ww, hw = shw * 1.06, hipw * 0.8, hipw * 0.94    # lean V-shape
        elif bw > 1.3:
            sw_, ww, hw = shw * 1.03, hipw * 0.94, hipw * 1.02   # big frame
        else:
            sw_, ww, hw = shw * 1.03, hipw * 0.86, hipw         # average
        nk = 3.8 * u
        ctx.move_to(-nk, sh_y - 3.0 * u - e)
        ctx.curve_to(-sw_ * 0.6, sh_y - 2.8 * u - e, -sw_ * 1.06 - e, sh_y - 2.2 * u, -sw_ * 1.06 - e, sh_y + 2.5 * u)
        ctx.curve_to(-sw_ * 1.06 - e, sh_y + 7 * u, -sw_ * 0.97 - e, sh_y + 9 * u, -sw_ * 0.93 - e, sh_y + 11.5 * u)
        ctx.curve_to(-sw_ * 0.9 - e, waist_y - 7 * u, -ww - e, waist_y - 4 * u, -ww - e, waist_y)
        if fit == 'baggy' and not O['shirtless']:
            bx_ = max(ww, hw) * 1.06 + e
            ctx.line_to(-bx_, waist_y)
            ctx.line_to(-bx_ - 0.6 * u, hip_y + hem_drop)
            ctx.curve_to(-bx_ * 0.5, hip_y + hem_drop + 0.8 * u, bx_ * 0.5, hip_y + hem_drop + 0.8 * u, bx_ + 0.6 * u, hip_y + hem_drop)
            ctx.line_to(bx_, waist_y)
        else:
            ctx.curve_to(-ww - e, waist_y + 4 * u, -hw - e, hip_y - 4 * u, -hw - e, hip_y + 1 * u)
            ctx.line_to(hw + e, hip_y + 1 * u)
            ctx.curve_to(hw + e, hip_y - 4 * u, ww + e, waist_y + 4 * u, ww + e, waist_y)
        ctx.curve_to(ww + e, waist_y - 4 * u, sw_ * 0.9 + e, waist_y - 7 * u, sw_ * 0.93 + e, sh_y + 11.5 * u)
        ctx.curve_to(sw_ * 0.97 + e, sh_y + 9 * u, sw_ * 1.06 + e, sh_y + 7 * u, sw_ * 1.06 + e, sh_y + 2.5 * u)
        ctx.curve_to(sw_ * 1.06 + e, sh_y - 2.2 * u, sw_ * 0.6, sh_y - 2.8 * u - e, nk, sh_y - 3.0 * u - e)
        ctx.close_path()

    def body_contours():
        """Soft chest/back contour lines (modest)."""
        if back:
            line(ctx, 0, sh_y + 2 * u, 0, hip_y - 3 * u, max(0.6, ow * 0.5), shade(O['jacket'] or O['shirt'], 0.75), 0.6)
            return
        c_ = shade(skin if O['shirtless'] else O['shirt'], 0.78)
        for k in (-1, 1):
            ctx.move_to(k * shw * 0.15, sh_y + (9 if P.female else 8) * u)
            ctx.curve_to(k * shw * 0.35, sh_y + (11 if P.female else 9.5) * u, k * shw * 0.6, sh_y + (10.5 if P.female else 9) * u,
                         k * shw * 0.75, sh_y + 7 * u)
            ctx.set_line_width(max(0.6, ow * 0.5))
            col(ctx, c_, 0.55)
            ctx.stroke()

    # arm drawing (behind/after torso)
    uL, fL, uR, fR = arms
    upper = 16 * u
    fore = 15 * u
    long_sl = O['sleeves'] == 'long' or O['jacket'] is not None
    fore_c = sleeve_c if long_sl else skin
    if O['gloves']:
        fore_c_end = O['gloves']
    hand_pos = {}

    def draw_arm(side, ua, fa):
        S_ = (side * (shw - limb_w * 0.35), sh_y + 1.5 * u)
        E_ = limb_pts(S_[0], S_[1], ua, upper)
        Wr = limb_pts(E_[0], E_[1], fa, fore)
        M_ = along(E_, Wr, 0.35)
        bare_upper = O['shirtless']
        # skin arm underneath (visible for short sleeves / shirtless)
        if not long_sl or O['shirtless']:
            chain(ctx, [S_, along(S_, E_, 0.45), E_, M_, Wr], [limb_w * 1.15, limb_w * (1.0 if P.female else 1.16), limb_w * 0.76, limb_w * (0.9 if P.female else 0.98), limb_w * 0.6], skin, ow)
            if O['shirtless']:
                # deltoid / bicep shading
                bm = along(S_, E_, 0.45)
                fill_ellipse(ctx, bm[0], bm[1], limb_w * 0.3, limb_w * 0.5, shade(skin, 1.08), 0.6)
            ex2, ey2 = E_
            ctx.arc(ex2, ey2, limb_w * 0.22, 0, PI)
            ctx.set_line_width(max(0.6, ow * 0.5))
            col(ctx, shade(skin, 0.7), 0.6)
            ctx.stroke()
        if not O['shirtless']:
            if long_sl:
                cuff = along(E_, Wr, 0.86)
                _sf = 1.25 if fit == 'baggy' else (0.92 if fit == 'slim' else 1.0)
                chain(ctx, [S_, along(S_, E_, 0.42), E_, along(E_, cuff, 0.4), cuff], [limb_w * 1.3 * _sf, limb_w * 1.26 * _sf, limb_w * 1.0 * _sf, limb_w * 1.06 * _sf, limb_w * 0.9 * _sf], sleeve_c, ow, tex=O.get('tex', {}).get('jacket' if O['jacket'] else 'shirt'))
                # elbow folds
                for k in (-1, 1):
                    q = along(S_, E_, 0.9 + 0.05 * k)
                    dx_, dy_ = math.cos(ua), -math.sin(ua)
                    line(ctx, q[0] - dx_ * limb_w * 0.3, q[1] - dy_ * limb_w * 0.3, q[0] + dx_ * limb_w * 0.2,
                         q[1] + dy_ * limb_w * 0.2 + 0.3 * u, max(0.6, ow * 0.5), shade(sleeve_c, 0.65), 0.8)
                # cuff band
                chain(ctx, [cuff, along(E_, Wr, 0.95)], [limb_w * 0.95, limb_w * 0.9], shade(sleeve_c, 0.82), ow)
                chain(ctx, [along(E_, Wr, 0.94), Wr], [limb_w * 0.62, limb_w * 0.6], skin, ow)
            else:
                sl = along(S_, E_, 0.95 if fit == 'baggy' else 0.55)
                chain(ctx, [S_, sl], [limb_w * (1.6 if fit == 'baggy' else 1.32), limb_w * (1.55 if fit == 'baggy' else 1.18)], sleeve_c, ow)
                dx_, dy_ = math.cos(ua), -math.sin(ua)
                line(ctx, sl[0] - dx_ * limb_w * 0.58, sl[1] - dy_ * limb_w * 0.58, sl[0] + dx_ * limb_w * 0.58,
                     sl[1] + dy_ * limb_w * 0.58, max(0.8, ow * 0.7), shade(sleeve_c, 0.7))
        if O['watch'] and side == -1:
            wx, wy = along(E_, Wr, 0.9)
            fill_ellipse(ctx, wx, wy, limb_w * 0.58, limb_w * 0.48, OUTLINE)
            fill_ellipse(ctx, wx, wy, limb_w * 0.5, limb_w * 0.4, '#f2c14e')
            fill_ellipse(ctx, wx, wy, limb_w * 0.3, limb_w * 0.25, '#e8f0ff')
        if O['gloves']:
            hx_, hy_ = limb_pts(Wr[0], Wr[1], fa, limb_w * 0.6)
            fill_ellipse(ctx, hx_, hy_, limb_w * 1.05 + ow, limb_w * 1.0 + ow, OUTLINE)
            fill_ellipse(ctx, hx_, hy_, limb_w * 1.05, limb_w * 1.0, O['gloves'])
            fill_ellipse(ctx, hx_ - limb_w * 0.3, hy_ - limb_w * 0.3, limb_w * 0.35, limb_w * 0.25, '#ffffff', 0.35)
            chain(ctx, [Wr, along(Wr, (hx_, hy_), 0.4)], [limb_w * 0.9, limb_w * 0.9], '#ffffff', ow)
        else:
            hx_, hy_ = draw_hand(ctx, Wr[0], Wr[1], fa, limb_w, skin, ow, open_=action in ('hands_up', 'stumble', 'push'))
        hand_pos[side] = (hx_, hy_)

    # torso fill
    if O['dress']:
        ctx.move_to(-hipw * 1.08, hip_y - 2 * u)
        ctx.line_to(hipw * 1.08, hip_y - 2 * u)
        ctx.curve_to(hipw * 1.2, hip_y + 6 * u, hipw * 1.3, hip_y + 14 * u, hipw * 1.32, hip_y + 19 * u)
        ctx.line_to(-hipw * 1.32, hip_y + 19 * u)
        ctx.curve_to(-hipw * 1.3, hip_y + 14 * u, -hipw * 1.2, hip_y + 6 * u, -hipw * 1.08, hip_y - 2 * u)
        ctx.close_path()
        col(ctx, O['dress'])
        ctx.fill_preserve()
        ctx.set_line_width(ow * 1.4)
        col(ctx, OUTLINE)
        ctx.stroke()
        if O.get('tex', {}).get('dress') == 'satin':
            for k, a_ in ((-0.4, 0.25), (0.35, 0.15)):
                ctx.move_to(k * hipw, hip_y)
                ctx.curve_to(k * hipw * 1.05, hip_y + 7 * u, k * hipw * 1.15, hip_y + 12 * u, k * hipw * 1.2, hip_y + 18 * u)
                ctx.set_line_width(1.6 * u)
                col(ctx, '#ffffff', a_)
                ctx.stroke()
    torso_path()
    col(ctx, skin if O['shirtless'] else O['shirt'])
    ctx.fill_preserve()
    ctx.set_line_width(ow * 1.6)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    col(ctx, OUTLINE)
    ctx.stroke()
    if not O['jacket']:
        body_contours()
    _tx = O.get('tex', {})
    if _tx.get('shirt') == 'coogi':
        ctx.save()
        torso_path()
        ctx.clip()
        cols_ = ['#c1121f', '#ffd60a', '#1d3557', '#2a9d8f', '#f4a261', '#ffffff', '#6a4c93']
        for i in range(-8, 9):
            for j in range(-2, 12):
                xx = i * 3.2 * u + (j % 2) * 1.6 * u
                yy = sh_y + j * 3.4 * u
                poly(ctx, [(xx, yy - 1.8 * u), (xx + 1.8 * u, yy), (xx, yy + 1.8 * u), (xx - 1.8 * u, yy)], cols_[(i * 3 + j * 2) % len(cols_)], 0.95)
        ctx.restore()
    if _tx.get('shirt') == 'hoodie' and not back:
        _py = hip_y - 11 * u
        rrect(ctx, -shw * 0.55, _py, shw * 1.1, 8 * u, 2.5 * u)
        col(ctx, shade(O['shirt'], 0.9))
        ctx.fill_preserve()
        ctx.set_line_width(max(0.6, ow * 0.6))
        col(ctx, OUTLINE, 0.6)
        ctx.stroke()
        for k in (-1, 1):
            line(ctx, k * 2.0 * u, sh_y - 1 * u, k * 2.4 * u, sh_y + 9 * u, max(0.7, 0.45 * u), '#f1f1f1')
            fill_ellipse(ctx, k * 2.4 * u, sh_y + 9.4 * u, 0.6 * u, 0.6 * u, '#cfcfcf')
        rect(ctx, -hipw, hip_y - 2.5 * u, hipw * 2, 2.5 * u, shade(O['shirt'], 0.8))
    if _tx.get('shirt') == 'satin' or _tx.get('dress') == 'satin':
        ctx.save()
        torso_path()
        ctx.clip()
        g = cairo.LinearGradient(-shw, 0, shw, 0)
        g.add_color_stop_rgba(0, 1, 1, 1, 0)
        g.add_color_stop_rgba(0.35, 1, 1, 1, 0.22)
        g.add_color_stop_rgba(0.5, 1, 1, 1, 0)
        ctx.rectangle(-shw * 1.2, sh_y - 4 * u, shw * 2.4, hip_y - sh_y + 6 * u)
        ctx.set_source(g)
        ctx.fill()
        ctx.restore()
    if not O['shirtless'] and not back:
        # shirt folds
        for k in (-1, 1):
            ctx.move_to(k * shw * 0.55, hip_y - 6 * u)
            ctx.curve_to(k * shw * 0.4, hip_y - 3 * u, k * shw * 0.3, hip_y - 2 * u, k * shw * 0.15, hip_y - 1.5 * u)
            ctx.set_line_width(max(0.6, ow * 0.5))
            col(ctx, shade(O['shirt'], 0.75), 0.7)
            ctx.stroke()
    if O['shirtless']:
        # chest/abs hints
        line(ctx, 0, sh_y + 5 * u, 0, hip_y - 4 * u, 0.6 * u, skin_d, 0.6)
        for k in (-1, 1):
            ctx.arc(k * shw * 0.42, sh_y + 7 * u, shw * 0.36, 0.2 * PI, 0.8 * PI)
            ctx.set_line_width(0.6 * u)
            col(ctx, skin_d, 0.6)
            ctx.stroke()
    if O['jersey'] and not back:
        text(ctx, O['jersey'], 0, sh_y + 13 * u, 7 * u, '#ffffff', bold=True)
    if O['stripe']:
        rect(ctx, -shw * 0.95, sh_y + 9 * u, shw * 1.9, 2.2 * u, O['stripe'])
    # belt / waist
    if not O['dress'] and not O['shirtless'] and fit != 'baggy':
        rect(ctx, -hipw, hip_y - 1.2 * u, hipw * 2, 2.6 * u, shade(O['pants'], 0.75))
    if O['trunks']:
        tc = O['trunks']
        ctx.move_to(-hipw * 1.05, hip_y - 3 * u)
        ctx.line_to(hipw * 1.05, hip_y - 3 * u)
        ctx.line_to(hipw * 1.25, hip_y + 13 * u)
        ctx.line_to(2 * u, hip_y + 13 * u)
        ctx.line_to(0, hip_y + 6 * u)
        ctx.line_to(-2 * u, hip_y + 13 * u)
        ctx.line_to(-hipw * 1.25, hip_y + 13 * u)
        ctx.close_path()
        col(ctx, tc)
        ctx.fill()
        rect(ctx, -hipw * 1.05, hip_y - 3 * u, hipw * 2.1, 3.2 * u, '#ffffff')
    # tie
    if O['tie'] and not back:
        poly(ctx, [(-1.2 * u, sh_y - 1 * u), (1.2 * u, sh_y - 1 * u), (2 * u, sh_y + 18 * u),
                   (0, sh_y + 21 * u), (-2 * u, sh_y + 18 * u)], O['tie'])
    # jacket
    if O['jacket']:
        jc = O['jacket']
        if back:
            torso_path(0.6 * u)
            col(ctx, jc)
            ctx.fill_preserve()
            ctx.set_line_width(ow * 1.6)
            col(ctx, OUTLINE)
            ctx.stroke()
            line(ctx, 0, sh_y, 0, hip_y, 0.5 * u, shade(jc, 0.8), 0.6)
        else:
            for k in (-1, 1):
                ctx.move_to(k * (shw + 0.6 * u), sh_y + 2 * u)
                ctx.curve_to(k * (shw + 0.6 * u), sh_y - 1.5 * u, k * shw * 0.6, sh_y - 2.6 * u,
                             k * shw * 0.28, sh_y - 2.6 * u)
                ctx.line_to(k * shw * 0.2, hip_y + 1.2 * u)
                ctx.line_to(k * (hipw + 0.8 * u), hip_y + 1.2 * u)
                _wy = sh_y + (hip_y - sh_y) * 0.64
                ctx.curve_to(k * (hipw * 0.98 + 0.6 * u), hip_y - 5 * u, k * (hipw * (0.86 if bw < 1.08 else 0.95) + 0.6 * u), _wy + 3 * u,
                             k * (hipw * (0.86 if bw < 1.08 else 0.95) + 0.6 * u), _wy)
                ctx.curve_to(k * (shw * 0.9 + 0.6 * u), _wy - 8 * u, k * (shw + 0.6 * u), sh_y + 8 * u, k * (shw + 0.6 * u), sh_y + 2 * u)
                ctx.close_path()
                col(ctx, jc)
                ctx.fill_preserve()
                ctx.set_line_width(ow * 1.4)
                col(ctx, OUTLINE)
                ctx.stroke()
                _jt = O.get('tex', {}).get('jacket')
                if _jt == 'leather':
                    ctx.move_to(k * shw * 0.75, sh_y + 3 * u)
                    ctx.curve_to(k * shw * 0.85, sh_y + 12 * u, k * hipw * 0.85, hip_y - 10 * u, k * hipw * 0.8, hip_y - 2 * u)
                    ctx.set_line_width(1.1 * u)
                    col(ctx, '#ffffff', 0.18)
                    ctx.stroke()
                    ctx.move_to(k * shw * 0.22, sh_y + 12 * u)
                    ctx.line_to(k * shw * 0.2, hip_y)
                    ctx.set_line_width(max(0.6, ow * 0.6))
                    ctx.set_dash([0.6 * u, 0.4 * u])
                    col(ctx, '#c9ccd1', 0.9)
                    ctx.stroke()
                    ctx.set_dash([])
                elif _jt == 'wool':
                    for j in range(5):
                        xx = k * (shw * 0.35 + j * shw * 0.13)
                        line(ctx, xx, sh_y + 2 * u, xx * 0.95, hip_y, max(0.4, ow * 0.3), shade(jc, 1.3), 0.3)
                # lapel
                poly(ctx, [(k * shw * 0.28, sh_y - 2.2 * u), (k * shw * 0.55, sh_y + 0.5 * u),
                           (k * shw * 0.3, sh_y + 12 * u), (k * shw * 0.2, sh_y + 12 * u)],
                     shade(jc, 0.78))
    elif O['collar'] and not back:
        for k in (-1, 1):
            poly(ctx, [(0, sh_y + 1 * u), (k * 4.5 * u, sh_y - 2.6 * u), (k * 5.5 * u, sh_y + 2.4 * u)],
                 shade(O['shirt'], 0.88))

    # arms
    draw_arm(-1, uL, fL)
    draw_arm(1, uR, fR)

    # props in hands
    if ex.get('candle_hand'):
        side = 1 if ex['candle_hand'] == 'R' else -1
        hx_, hy_ = hand_pos[side]
        rect(ctx, hx_ - 1.2 * u, hy_ - 7 * u, 2.4 * u, 7 * u, '#fff4d6')
        fl = 1 + 0.15 * math.sin(t * 23 + phase * 7)
        radial_glow(ctx, hx_, hy_ - 9 * u, 9 * u, '#ffcc66', 0.55)
        fill_ellipse(ctx, hx_, hy_ - 9 * u, 1.2 * u, 2.4 * u * fl, '#ffb703')
        fill_ellipse(ctx, hx_, hy_ - 8.6 * u, 0.6 * u, 1.2 * u * fl, '#fff1c1')
    if ex.get('sign') and sign_text:
        lx, ly = hand_pos[-1]
        rx, ry = hand_pos[1]
        sw = max(abs(rx - lx) + 10 * u, 34 * u)
        cxs = (lx + rx) / 2
        fill_rrect(ctx, cxs - sw / 2, min(ly, ry) - 15 * u, sw, 14 * u, 1.5 * u, '#fdf6e3')
        sz = fit_size(ctx, sign_text, sw - 3 * u, 6 * u)
        text(ctx, sign_text, cxs, min(ly, ry) - 8 * u, sz, '#c1121f')
    if ex.get('gavel'):
        hx_, hy_ = hand_pos[1]
        ua = arms[3]
        gx, gy = limb_pts(hx_, hy_, ua, 7 * u)
        line(ctx, hx_, hy_, gx, gy, 1.4 * u, '#6b3e1f')
        ctx.save()
        ctx.translate(gx, gy)
        ctx.rotate(-ua)
        fill_rrect(ctx, -5 * u, -2.2 * u, 10 * u, 4.4 * u, 1.2 * u, '#7a4520')
        ctx.restore()
    if ex.get('phone') or ex.get('phone1'):
        if ex.get('phone'):
            px_ = (hand_pos[-1][0] + hand_pos[1][0]) / 2
            py_ = (hand_pos[-1][1] + hand_pos[1][1]) / 2 - 2 * u
        else:
            px_, py_ = hand_pos[-1][0], hand_pos[-1][1] - 3 * u
        fill_rrect(ctx, px_ - 3.4 * u, py_ - 6 * u, 6.8 * u, 11 * u, 1.2 * u, '#15151a')
        fill_rrect(ctx, px_ - 2.8 * u, py_ - 5.3 * u, 5.6 * u, 9.4 * u, 0.8 * u, '#7fd3ff')
        rect(ctx, px_ - 2.2 * u, py_ - 4 * u, 4.4 * u, 1 * u, '#ffffff', 0.8)
        rect(ctx, px_ - 2.2 * u, py_ - 2.2 * u, 3.2 * u, 0.8 * u, '#ff3d8b', 0.9)
        if not back:
            radial_glow(ctx, px_, py_ - 8 * u, 14 * u, '#7fd3ff', 0.18)
    if ex.get('pen'):
        hx_, hy_ = hand_pos[1]
        line(ctx, hx_, hy_, hx_ - 3 * u, hy_ + 4 * u, 0.9 * u, '#1d3557')
    if ex.get('mic'):
        hx_, hy_ = hand_pos[-1]
        line(ctx, hx_, hy_, hx_ + 1 * u, hy_ - 6 * u, 1.8 * u, '#222222')
        fill_ellipse(ctx, hx_ + 1 * u, hy_ - 7.5 * u, 2.2 * u, 2.6 * u, '#9aa0a6')

    if O.get('hood') and not O['shirtless']:
        hc_ = O['jacket'] or O['shirt']
        fill_rrect(ctx, -shw * 0.62 - ow, sh_y - 6.5 * u - ow, shw * 1.24 + 2 * ow, 8 * u + 2 * ow, 4 * u, OUTLINE)
        fill_rrect(ctx, -shw * 0.62, sh_y - 6.5 * u, shw * 1.24, 8 * u, 4 * u, hc_)
    # ---------------------------------------------------- neck & chain
    nw = 3.6 * u * (1 + (bw - 1) * 0.6)
    _ny0 = head_cy + head_ry * 0.55
    _nh = (neck_y - _ny0) + 3 * u
    rect(ctx, -nw - ow * 0.8, _ny0, nw * 2 + ow * 1.6, _nh, OUTLINE)
    rect(ctx, -nw, _ny0, nw * 2, _nh, skin_d)
    if not back and not O['shirtless'] and not O['jacket'] and not O['dress']:
        # crew neckline
        ctx.arc(0, sh_y - 2.4 * u, nw * 1.25, 0, PI)
        col(ctx, skin_d)
        ctx.fill()
    if O['chain'] and not back:
        cc = '#f2c14e' if O['chain'] == 'gold' else '#d9dde3'
        ctx.move_to(-nw * 1.3, sh_y - 2 * u)
        ctx.curve_to(-nw * 1.4, sh_y + 8 * u, nw * 1.4, sh_y + 8 * u, nw * 1.3, sh_y - 2 * u)
        ctx.set_line_width(1.0 * u)
        col(ctx, cc)
        ctx.set_dash([1.2 * u, 0.5 * u])
        ctx.stroke()
        ctx.set_dash([])
        if O['pendant']:
            pt = O['pendant']
            psz = 4.2 * u
            pw = max(text_w(ctx, pt, psz) + 3 * u, 9 * u)
            fill_rrect(ctx, -pw / 2, sh_y + 6.5 * u, pw, 7 * u, 1.6 * u, cc)
            rrect(ctx, -pw / 2, sh_y + 6.5 * u, pw, 7 * u, 1.6 * u)
            ctx.set_line_width(0.5 * u)
            col(ctx, shade(cc, 0.6))
            ctx.stroke()
            text(ctx, pt, 0, sh_y + 10 * u, psz, '#3a2a00')
            sparkle(ctx, pw / 2 - 0.5 * u, sh_y + 7 * u,
                    (1.2 + math.sin(t * 6 + phase) * 0.8) * u, '#ffffff', 0.9)
    if O['tag'] and O['trunks'] and not back:
        tsz = 2.6 * u
        text(ctx, O['tag'], 0, hip_y - 1.4 * u, tsz, '#111111')
    elif O['tag'] and not back:
        tg = O['tag']
        tsz = 3.6 * u
        tw_ = max(text_w(ctx, tg, tsz) + 3 * u, 10 * u)
        tx = -shw * 0.55 - tw_ / 2 if True else 0
        tx = -tw_ / 2 + (-shw * 0.45 if O['chain'] else -shw * 0.35)
        ty = sh_y + 15 * u if O['chain'] else sh_y + 6 * u
        fill_rrect(ctx, tx, ty, tw_, 7 * u, 1 * u, '#ffffff')
        rect(ctx, tx, ty, tw_, 2.2 * u, '#c1121f')
        text(ctx, tg, tx + tw_ / 2, ty + 4.6 * u, tsz, '#111111')

    # ---------------------------------------------------- uniform accessories
    _acc = O.get('acc', ())
    if 'duty_belt' in _acc:
        bwid = hipw * 2.35
        by_ = hip_y - 3.2 * u
        rect(ctx, -bwid / 2 - ow * 0.6, by_ - ow * 0.6, bwid + ow * 1.2, 4.2 * u + ow * 1.2, OUTLINE)
        rect(ctx, -bwid / 2, by_, bwid, 4.2 * u, '#141414')
        fill_rrect(ctx, -2.2 * u, by_ + 0.4 * u, 4.4 * u, 3.4 * u, 0.6 * u, '#c9ccd1')
        gs = -1 if facing == 'l' else 1
        hx = gs * bwid * 0.42
        # holster with pistol grip
        fill_rrect(ctx, hx - 2.6 * u, by_ + 1.5 * u, 5.2 * u, 11 * u, 1.2 * u, '#0d0d0d')
        fill_rrect(ctx, hx - 1.6 * u, by_ - 3.2 * u, 3.4 * u, 5.4 * u, 0.8 * u, '#2a2a2a')
        rect(ctx, hx - 2.6 * u, by_ + 3.5 * u, 5.2 * u, 1.0 * u, '#3a3a3a')
        # radio + cuff pouch on the other side
        fill_rrect(ctx, -gs * bwid * 0.38 - 2 * u, by_ + 1 * u, 4 * u, 6.5 * u, 0.8 * u, '#1f1f1f')
        line(ctx, -gs * bwid * 0.38 + 1 * u, by_ + 1 * u, -gs * bwid * 0.38 + 1 * u, by_ - 4 * u, 0.7 * u, '#1f1f1f')
        fill_rrect(ctx, -gs * bwid * 0.18 - 1.6 * u, by_ + 0.8 * u, 3.2 * u, 3.6 * u, 0.6 * u, '#262626')
    if 'badge' in _acc and not back:
        bx_ = shw * 0.68
        star(ctx, bx_, sh_y + 9 * u, 3.4 * u, 1.8 * u, 7, 0, '#f2c14e')
        fill_ellipse(ctx, bx_, sh_y + 9 * u, 1.1 * u, 1.1 * u, '#b8860b')
        # shoulder radio mic
        fill_rrect(ctx, -bx_ * 0.9 - 1.2 * u, sh_y + 1.5 * u, 2.4 * u, 3.6 * u, 0.6 * u, '#1a1a1a')
    if 'fbi' in _acc:
        if back:
            text(ctx, 'FBI', 0, sh_y + 16 * u, 9 * u, '#ffd60a')
        else:
            text(ctx, 'FBI', shw * 0.4, sh_y + 9 * u, 3.6 * u, '#ffd60a')

    # ---------------------------------------------------- head
    hood_up = O.get('hood_up') and not O['shirtless']
    if hood_up:
        hc_ = O['jacket'] or O['shirt']
        fill_ellipse(ctx, 0, head_cy - head_ry * 0.1, head_rx * 1.38 + ow, head_ry * 1.3 + ow, OUTLINE)
        fill_ellipse(ctx, 0, head_cy - head_ry * 0.1, head_rx * 1.38, head_ry * 1.3, hc_)
        poly(ctx, [(-head_rx * 1.3, head_cy + head_ry * 0.3), (head_rx * 1.3, head_cy + head_ry * 0.3),
                   (shw * 0.75, sh_y + 2 * u), (-shw * 0.75, sh_y + 2 * u)], hc_)
    draw_head(ctx, P, O, 0, head_cy, head_rx, head_ry, facing, t, expr, phase, gaze, talk)
    if hood_up and not back:
        ctx.save()
        ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        ellipse(ctx, 0, head_cy - head_ry * 0.1, head_rx * 1.38, head_ry * 1.3)
        ellipse(ctx, 0, head_cy + head_ry * 0.12, head_rx * 0.98, head_ry * 1.02)
        col(ctx, O['jacket'] or O['shirt'])
        ctx.fill()
        ellipse(ctx, 0, head_cy + head_ry * 0.12, head_rx * 0.98, head_ry * 1.02)
        ctx.set_line_width(ow * 1.4)
        col(ctx, OUTLINE)
        ctx.stroke()
        ellipse(ctx, 0, head_cy + head_ry * 0.12, head_rx * 1.1, head_ry * 1.12)
        ctx.set_line_width(ow)
        col(ctx, shade(O['jacket'] or O['shirt'], 0.7), 0.7)
        ctx.stroke()
        ctx.restore()
    elif hood_up and back:
        ellipse(ctx, 0, head_cy - head_ry * 0.1, head_rx * 1.38, head_ry * 1.3)
        col(ctx, O['jacket'] or O['shirt'])
        ctx.fill()
    ctx.restore()
    return dict(head=(x, y + head_cy), u=u)


def draw_head(ctx, P, O, cx, cy, rx, ry, facing, t, expr, phase, gaze, talk):
    skin = P.skin
    skin_d = shade(skin, 0.82)
    back = facing == 'back'
    fo = {'front': 0.0, 'back': 0.0, 'l': -0.28, 'r': 0.28}[facing]
    u = rx / 8.2
    # ears
    for k in (-1, 1):
        if fo * k > 0.1:
            continue  # ear on the turned-toward side is hidden in 3/4 view
        ex_ = cx + k * rx * (0.97 if fo == 0 else 0.86)
        _o = max(1.0, 0.5 * u)
        fill_ellipse(ctx, ex_, cy + ry * 0.05, rx * 0.2 + _o, ry * 0.24 + _o, OUTLINE)
        fill_ellipse(ctx, ex_, cy + ry * 0.05, rx * 0.2, ry * 0.24, skin)
        fill_ellipse(ctx, ex_ + (k * rx * 0.03), cy + ry * 0.05, rx * 0.1, ry * 0.14, skin_d)
        if P.earrings and not back:
            ec = '#f2c14e' if 'gold' in P.earrings else '#e8eef7'
            if 'hoop' in P.earrings:
                ctx.arc(ex_, cy + ry * 0.36, rx * 0.12, 0, 2 * PI)
                ctx.set_line_width(0.7 * u)
                col(ctx, ec)
                ctx.stroke()
            else:
                fill_ellipse(ctx, ex_, cy + ry * 0.3, rx * 0.07, rx * 0.07, ec)
    # head shape
    ctx.save()
    ctx.move_to(cx, cy - ry)
    ctx.curve_to(cx + rx * 1.05, cy - ry, cx + rx * 1.02, cy + ry * 0.25, cx + rx * 0.82, cy + ry * 0.55)
    ctx.curve_to(cx + rx * 0.6, cy + ry * 0.95, cx + rx * 0.3, cy + ry * 1.02, cx, cy + ry * 1.02)
    ctx.curve_to(cx - rx * 0.3, cy + ry * 1.02, cx - rx * 0.6, cy + ry * 0.95, cx - rx * 0.82, cy + ry * 0.55)
    ctx.curve_to(cx - rx * 1.02, cy + ry * 0.25, cx - rx * 1.05, cy - ry, cx, cy - ry)
    ctx.close_path()
    col(ctx, skin)
    ctx.fill_preserve()
    ctx.set_line_width(max(1.0, 0.5 * u) * 1.6)
    col(ctx, OUTLINE)
    ctx.stroke_preserve()
    ctx.clip()
    # side shading
    g = cairo.LinearGradient(cx - rx, cy, cx + rx, cy)
    r_, g_, b_ = shade(skin, 0.78)
    g.add_color_stop_rgba(0, r_, g_, b_, 0.0)
    g.add_color_stop_rgba(0.75, r_, g_, b_, 0.0)
    g.add_color_stop_rgba(1, r_, g_, b_, 0.45)
    ctx.rectangle(cx - rx * 1.2, cy - ry * 1.2, rx * 2.4, ry * 2.4)
    ctx.set_source(g)
    ctx.fill()
    ctx.restore()

    if AUDIT['on'] and not back:
        fb_ = _dev_box(ctx, cx - rx * 0.85, cy - ry * 0.55, cx + rx * 0.85, cy + ry * 1.0)
        FACE_BOXES.append(fb_)
        if fb_[0] < SAFE_BOX[0] or fb_[1] < SAFE_BOX[1] or fb_[2] > SAFE_BOX[2] or fb_[3] > SAFE_BOX[3]:
            SAFE_HITS.append('<face %d,%d>' % (round(fb_[0], -1), round(fb_[1], -1)))
    hc = P.hair_color
    # ------------------------------------------------ hair on head
    hair = P.hair
    if back:
        if hair == 'bald':
            fill_ellipse(ctx, cx - rx * 0.3, cy - ry * 0.55, rx * 0.35, ry * 0.18, '#ffffff', 0.18)
        else:
            ctx.save()
            ellipse(ctx, cx, cy - ry * 0.05, rx * 1.02, ry * 1.0)
            ctx.clip()
            top = cy + ry * (0.45 if hair not in ('fade', 'short', 'gray_short') else 0.2)
            rect(ctx, cx - rx * 1.2, cy - ry * 1.2, rx * 2.4, top - (cy - ry * 1.2), hc)
            if hair == 'fade':
                vgrad(ctx, cx - rx * 1.2, top - ry * 0.4, rx * 2.4, ry * 0.6,
                      [(0, hc, 1), (1, hc, 0)])
            if hair in ('cornrows',):
                for i in range(-3, 4):
                    line(ctx, cx + i * rx * 0.25, cy - ry, cx + i * rx * 0.25, top, 0.6 * u, shade(hc, 1.5), 0.6)
            ctx.restore()
            if hair == 'bun':
                fill_ellipse(ctx, cx, cy - ry * 0.95, rx * 0.4, ry * 0.3, hc)
            if hair == 'ponytail':
                fill_ellipse(ctx, cx, cy + ry * 0.3, rx * 0.25, ry * 0.7, hc)
    else:
        if hair == 'bald':
            fill_ellipse(ctx, cx - rx * 0.3 + fo * rx, cy - ry * 0.62, rx * 0.38, ry * 0.17, '#ffffff', 0.28)
            fill_ellipse(ctx, cx - rx * 0.05 + fo * rx, cy - ry * 0.78, rx * 0.12, ry * 0.06, '#ffffff', 0.35)
        elif hair == 'long_sidepart':
            # crown + deep side part, swoop across forehead, face-framing strands
            ow_ = max(1.0, 0.5 * u)
            part_x = cx - rx * 0.38 + fo * rx * 0.5
            def crown():
                ctx.move_to(cx - rx * 1.12, cy + ry * 0.55)
                ctx.curve_to(cx - rx * 1.25, cy - ry * 0.6, cx - rx * 0.9, cy - ry * 1.2, part_x, cy - ry * 1.12)
                ctx.curve_to(cx + rx * 0.6, cy - ry * 1.2, cx + rx * 1.28, cy - ry * 0.6, cx + rx * 1.12, cy + ry * 0.75)
                ctx.line_to(cx + rx * 0.86, cy + ry * 0.7)
                ctx.curve_to(cx + rx * 0.92, cy - ry * 0.05, cx + rx * 0.5, cy - ry * 0.45, cx - rx * 0.05, cy - ry * 0.48)
                ctx.curve_to(cx - rx * 0.5, cy - ry * 0.6, part_x - rx * 0.2, cy - ry * 0.9, part_x, cy - ry * 0.98)
                ctx.curve_to(cx - rx * 0.75, cy - ry * 0.7, cx - rx * 0.88, cy - ry * 0.1, cx - rx * 0.86, cy + ry * 0.55)
                ctx.close_path()
            crown()
            col(ctx, hc)
            ctx.fill_preserve()
            ctx.set_line_width(ow_ * 1.3)
            col(ctx, OUTLINE)
            ctx.stroke()
            # part line + shine
            line(ctx, part_x, cy - ry * 1.1, part_x + rx * 0.05, cy - ry * 0.98, 0.5 * u, shade(hc, 0.5))
            ctx.move_to(cx + rx * 0.05, cy - ry * 0.95)
            ctx.curve_to(cx + rx * 0.45, cy - ry * 0.98, cx + rx * 0.75, cy - ry * 0.7, cx + rx * 0.85, cy - ry * 0.3)
            ctx.set_line_width(1.2 * u)
            col(ctx, shade(hc, 2.4), 0.35)
            ctx.stroke()
        elif hair in ('short', 'fade', 'gray_short', 'cornrows', 'long', 'locs', 'braids_long',
                      'afro', 'bun', 'ponytail', 'curly', 'waves', 'buzz', 'edgeup'):
            ctx.save()
            ellipse(ctx, cx, cy - ry * 0.05, rx * 1.03, ry * 1.0)
            ctx.clip()
            hl = {'short': 0.42, 'fade': 0.42, 'gray_short': 0.45, 'cornrows': 0.5, 'long': 0.55,
                  'locs': 0.55, 'braids_long': 0.55, 'afro': 0.5, 'bun': 0.5, 'ponytail': 0.5,
                  'curly': 0.5, 'waves': 0.42, 'buzz': 0.44, 'edgeup': 0.4}[hair]
            ctx.move_to(cx - rx * 1.2, cy - ry * 1.2)
            ctx.line_to(cx + rx * 1.2, cy - ry * 1.2)
            ctx.line_to(cx + rx * 1.2, cy - ry * 0.05)
            ctx.line_to(cx + rx * 0.92, cy - ry * 0.05)
            ctx.curve_to(cx + rx * 0.8, cy - ry * (hl + 0.05), cx + rx * 0.5 + fo * rx, cy - ry * hl,
                         cx + fo * rx * 0.5, cy - ry * hl)
            ctx.curve_to(cx - rx * 0.5 + fo * rx, cy - ry * hl, cx - rx * 0.8, cy - ry * (hl + 0.05),
                         cx - rx * 0.92, cy - ry * 0.05)
            ctx.line_to(cx - rx * 1.2, cy - ry * 0.05)
            ctx.close_path()
            col(ctx, hc)
            ctx.fill()
            if hair == 'buzz':
                rng_ = random.Random(7)
                for k in range(40):
                    bx_ = cx + rng_.uniform(-rx, rx)
                    by_ = cy - ry * rng_.uniform(0.5, 1.0)
                    fill_ellipse(ctx, bx_, by_, 0.25 * u, 0.25 * u, shade(hc, 0.55) if sum(hx(hc)) > 1.8 else shade(hc, 1.6), 0.5)
            if hair == 'edgeup':
                # crisp line-up: squared temples and sideburns
                for k in (-1, 1):
                    ctx.move_to(cx + k * rx * 0.95, cy - ry * 0.05)
                    ctx.line_to(cx + k * rx * 0.72, cy - ry * 0.05)
                    ctx.line_to(cx + k * rx * 0.7, cy - ry * 0.32)
                    ctx.line_to(cx + k * rx * 0.5, cy - ry * 0.4)
                    ctx.line_to(cx + k * rx * 0.95, cy - ry * 0.5)
                    ctx.close_path()
                    col(ctx, hc)
                    ctx.fill()
                line(ctx, cx - rx * 0.5, cy - ry * 0.4, cx + rx * 0.5, cy - ry * 0.4, 0.45 * u, shade(hc, 0.4), 0.9)
            if hair == 'fade':
                for k in (-1, 1):
                    g = cairo.LinearGradient(cx + k * rx * 0.75, 0, cx + k * rx * 1.0, 0)
                    r_, g_, b_ = hx(skin)
                    g.add_color_stop_rgba(0, r_, g_, b_, 0)
                    g.add_color_stop_rgba(1, r_, g_, b_, 0.55)
                    ctx.rectangle(cx + min(k * rx * 0.75, k * rx * 1.05), cy - ry * 0.7, rx * 0.3, ry * 0.7)
                    ctx.set_source(g)
                    ctx.fill()
            if hair == 'cornrows':
                for i in range(-3, 4):
                    line(ctx, cx + i * rx * 0.22 + fo * rx * 0.5, cy - ry * 0.5,
                         cx + i * rx * 0.3, cy - ry * 1.1, 0.6 * u, shade(hc, 1.6), 0.55)
            if hair == 'waves':
                for i in range(3):
                    ctx.arc(cx + fo * rx * 0.5, cy + ry * 0.2, ry * (0.75 + i * 0.12), 1.2 * PI, 1.8 * PI)
                    ctx.set_line_width(0.5 * u)
                    col(ctx, shade(hc, 1.6), 0.5)
                    ctx.stroke()
            if hair == 'curly':
                for i in range(7):
                    fill_ellipse(ctx, cx - rx * 0.8 + i * rx * 0.27, cy - ry * hl, rx * 0.2, ry * 0.15, hc)
            ctx.restore()
            if hair == 'bun':
                fill_ellipse(ctx, cx, cy - ry * 1.02, rx * 0.42, ry * 0.3, hc)
            if hair == 'curly':
                for i in range(6):
                    fill_ellipse(ctx, cx - rx * 0.75 + i * rx * 0.3, cy - ry * 0.95, rx * 0.22, ry * 0.17, hc)
            if hair in ('long', 'locs', 'braids_long'):
                for k in (-1, 1):
                    rrect(ctx, cx + k * rx * 0.98 - rx * 0.22, cy - ry * 0.4, rx * 0.44, ry * 1.2, rx * 0.2)
                    col(ctx, hc)
                    ctx.fill()

    # hats
    hat = O.get('hat') if O else None
    if hat:
        kind, hcol = hat
        if kind == 'beanie':
            ctx.save()
            ctx.move_to(cx - rx * 1.05, cy - ry * 0.35)
            ctx.curve_to(cx - rx * 1.05, cy - ry * 1.45, cx + rx * 1.05, cy - ry * 1.45, cx + rx * 1.05, cy - ry * 0.35)
            ctx.close_path()
            col(ctx, hcol)
            ctx.fill()
            fill_rrect(ctx, cx - rx * 1.08, cy - ry * 0.55, rx * 2.16, ry * 0.3, ry * 0.1, shade(hcol, 0.8))
            for i in range(16):
                xx = cx - rx * 1.0 + i * rx * 2.0 / 15
                line(ctx, xx, cy - ry * 0.55, xx, cy - ry * 0.26, max(0.4, rx * 0.02), shade(hcol, 0.6), 0.6)
                line(ctx, xx, cy - ry * 0.6, xx + rx * 0.05 * (1 if xx > cx else -1), cy - ry * 1.2, max(0.4, rx * 0.02), shade(hcol, 1.2), 0.35)
            ctx.restore()
        elif kind == 'police':
            # peaked police cap: crown, band, badge, black visor
            ctx.move_to(cx - rx * 1.05, cy - ry * 0.55)
            ctx.curve_to(cx - rx * 1.35, cy - ry * 1.55, cx + rx * 1.35, cy - ry * 1.55, cx + rx * 1.05, cy - ry * 0.55)
            ctx.close_path()
            col(ctx, OUTLINE)
            ctx.set_line_width(max(1.0, rx * 0.06))
            ctx.stroke_preserve()
            col(ctx, hcol)
            ctx.fill()
            fill_rrect(ctx, cx - rx * 1.07, cy - ry * 0.78, rx * 2.14, ry * 0.26, ry * 0.06, '#0d0d0d')
            if not back:
                star(ctx, cx + fo * rx * 0.5, cy - ry * 1.02, rx * 0.2, rx * 0.11, 7, 0, '#f2c14e')
                ellipse(ctx, cx + fo * rx * 0.9, cy - ry * 0.52, rx * (1.0 if fo == 0 else 0.85), ry * 0.13)
                col(ctx, '#0a0a0a')
                ctx.fill()
        elif kind == 'cap':
            ctx.move_to(cx - rx * 1.02, cy - ry * 0.4)
            ctx.curve_to(cx - rx * 1.02, cy - ry * 1.35, cx + rx * 1.02, cy - ry * 1.35, cx + rx * 1.02, cy - ry * 0.4)
            ctx.close_path()
            col(ctx, hcol)
            ctx.fill()
            if not back:
                d = 1 if fo >= 0 else -1
                ellipse(ctx, cx + fo * rx * 1.6, cy - ry * 0.42, rx * (0.95 if fo == 0 else 0.8), ry * 0.16)
                col(ctx, shade(hcol, 0.75))
                ctx.fill()
            for k in (-0.45, 0.0, 0.45):
                ctx.move_to(cx + k * rx * 0.3, cy - ry * 1.12)
                ctx.curve_to(cx + k * rx * 0.9, cy - ry * 0.95, cx + k * rx * 1.6, cy - ry * 0.6, cx + k * rx * 1.9, cy - ry * 0.42)
                ctx.set_line_width(max(0.5, rx * 0.03))
                col(ctx, shade(hcol, 1.5), 0.6)
                ctx.stroke()
            fill_ellipse(ctx, cx, cy - ry * 1.12, rx * 0.1, ry * 0.06, shade(hcol, 1.3))
        elif kind == 'bandana':
            ctx.move_to(cx - rx * 1.04, cy - ry * 0.3)
            ctx.curve_to(cx - rx * 1.04, cy - ry * 1.3, cx + rx * 1.04, cy - ry * 1.3, cx + rx * 1.04, cy - ry * 0.3)
            ctx.close_path()
            col(ctx, hcol)
            ctx.fill()
            for i in range(5):
                fill_ellipse(ctx, cx - rx * 0.6 + i * rx * 0.3, cy - ry * 0.7, rx * 0.06, rx * 0.06, '#ffffff', 0.8)
            # knot
            kx = cx - rx * 0.9 if not back else cx
            poly(ctx, [(kx, cy - ry * 0.55), (kx - rx * 0.5, cy - ry * 0.2), (kx - rx * 0.2, cy - ry * 0.75)], hcol)
        elif kind == 'kangol':
            ctx.move_to(cx - rx * 1.12, cy - ry * 0.42)
            ctx.curve_to(cx - rx * 1.15, cy - ry * 1.42, cx + rx * 1.15, cy - ry * 1.42, cx + rx * 1.12, cy - ry * 0.42)
            ctx.close_path()
            col(ctx, hcol)
            ctx.fill_preserve()
            ctx.set_line_width(max(1.0, 0.5 * u) * 1.2)
            col(ctx, OUTLINE)
            ctx.stroke()
            fill_ellipse(ctx, cx, cy - ry * 0.42, rx * 1.3, ry * 0.13, shade(hcol, 0.8))
            for i in range(5):
                ctx.move_to(cx - rx * 1.0, cy - ry * (0.55 + i * 0.16))
                ctx.curve_to(cx - rx * 0.4, cy - ry * (0.6 + i * 0.16), cx + rx * 0.4, cy - ry * (0.6 + i * 0.16), cx + rx * 1.0, cy - ry * (0.55 + i * 0.16))
                ctx.set_line_width(max(0.4, rx * 0.025))
                col(ctx, shade(hcol, 1.25), 0.5)
                ctx.stroke()
        elif kind == 'cap_back':
            ctx.move_to(cx - rx * 1.03, cy - ry * 0.4)
            ctx.curve_to(cx - rx * 1.03, cy - ry * 1.38, cx + rx * 1.03, cy - ry * 1.38, cx + rx * 1.03, cy - ry * 0.4)
            ctx.close_path()
            col(ctx, hcol)
            ctx.fill_preserve()
            ctx.set_line_width(max(1.0, 0.5 * u) * 1.2)
            col(ctx, OUTLINE)
            ctx.stroke()
            if not back:
                # back opening + strap now on the forehead
                ctx.arc(cx, cy - ry * 0.4, rx * 0.32, PI, 2 * PI)
                ctx.close_path()
                col(ctx, shade(P.hair_color if P.hair != 'bald' else P.skin, 1.0))
                ctx.fill()
                rect(ctx, cx - rx * 0.34, cy - ry * 0.46, rx * 0.68, ry * 0.07, shade(hcol, 0.6))
                fill_rrect(ctx, cx - rx * 0.1, cy - ry * 0.5, rx * 0.2, ry * 0.12, rx * 0.03, '#c9ccd1')
            else:
                fill_ellipse(ctx, cx, cy - ry * 0.4, rx * 0.95, ry * 0.16, shade(hcol, 0.75))
            fill_ellipse(ctx, cx, cy - ry * 1.15, rx * 0.1, ry * 0.06, shade(hcol, 1.3))
        elif kind == 'cap_tilt':
            ctx.save()
            ctx.translate(cx, cy - ry * 0.6)
            ctx.rotate(0.28)
            ctx.move_to(-rx * 1.03, ry * 0.2)
            ctx.curve_to(-rx * 1.03, -ry * 0.8, rx * 1.03, -ry * 0.8, rx * 1.03, ry * 0.2)
            ctx.close_path()
            col(ctx, hcol)
            ctx.fill_preserve()
            ctx.set_line_width(max(1.0, 0.5 * u) * 1.2)
            col(ctx, OUTLINE)
            ctx.stroke()
            if not back:
                ellipse(ctx, rx * 0.95, ry * 0.18, rx * 0.75, ry * 0.15)
                col(ctx, shade(hcol, 0.7))
                ctx.fill_preserve()
                col(ctx, OUTLINE)
                ctx.set_line_width(max(1.0, 0.5 * u))
                ctx.stroke()
            for k in (-0.45, 0.0, 0.45):
                ctx.move_to(k * rx * 0.3, -ry * 0.55)
                ctx.curve_to(k * rx * 0.9, -ry * 0.35, k * rx * 1.6, -ry * 0.05, k * rx * 1.9, ry * 0.15)
                ctx.set_line_width(max(0.5, rx * 0.03))
                col(ctx, shade(hcol, 1.5), 0.6)
                ctx.stroke()
            ctx.restore()
        elif kind == 'bandana_front':
            ctx.move_to(cx - rx * 1.05, cy - ry * 0.28)
            ctx.curve_to(cx - rx * 1.05, cy - ry * 1.3, cx + rx * 1.05, cy - ry * 1.3, cx + rx * 1.05, cy - ry * 0.28)
            ctx.close_path()
            col(ctx, hcol)
            ctx.fill()
            for k in (-1, 1):
                ctx.move_to(cx + k * rx * 0.08, cy - ry * 1.0)
                ctx.curve_to(cx + k * rx * 0.35, cy - ry * 1.32, cx + k * rx * 0.62, cy - ry * 1.3, cx + k * rx * 0.7, cy - ry * 1.18)
                ctx.curve_to(cx + k * rx * 0.55, cy - ry * 1.12, cx + k * rx * 0.3, cy - ry * 1.05, cx + k * rx * 0.1, cy - ry * 0.9)
                ctx.close_path()
                col(ctx, hcol)
                ctx.fill()
            fill_ellipse(ctx, cx, cy - ry * 1.0, rx * 0.28, ry * 0.2, hcol)
            # paisley print
            ctx.save()
            ctx.move_to(cx - rx * 1.05, cy - ry * 0.28)
            ctx.curve_to(cx - rx * 1.05, cy - ry * 1.3, cx + rx * 1.05, cy - ry * 1.3, cx + rx * 1.05, cy - ry * 0.28)
            ctx.close_path()
            ctx.clip()
            for i, (px_, py_) in enumerate(((-0.65, -0.45), (-0.2, -0.75), (0.3, -0.5), (0.7, -0.62), (0.0, -0.98), (-0.55, -0.85), (0.55, -0.95))):
                ctx.save()
                ctx.translate(cx + px_ * rx, cy + py_ * ry)
                ctx.rotate(0.6 + i * 0.9)
                ctx.move_to(0, -rx * 0.13)
                ctx.curve_to(rx * 0.14, -rx * 0.12, rx * 0.12, rx * 0.12, 0, rx * 0.1)
                ctx.curve_to(-rx * 0.1, rx * 0.05, -rx * 0.05, -rx * 0.06, rx * 0.05, -rx * 0.22)
                ctx.close_path()
                ctx.set_line_width(max(0.5, rx * 0.025))
                col(ctx, '#ffffff', 0.95)
                ctx.stroke()
                fill_ellipse(ctx, rx * 0.02, rx * 0.0, rx * 0.03, rx * 0.03, '#ffffff', 0.95)
                ctx.restore()
            for i in range(14):
                a_ = i * 0.7
                fill_ellipse(ctx, cx + math.cos(a_) * rx * 0.85, cy - ry * 0.4 - abs(math.sin(a_)) * ry * 0.6, rx * 0.025, rx * 0.025, '#ffffff', 0.9)
            ctx.restore()
            # band edge
            ctx.move_to(cx - rx * 1.05, cy - ry * 0.3)
            ctx.curve_to(cx - rx * 0.5, cy - ry * 0.42, cx + rx * 0.5, cy - ry * 0.42, cx + rx * 1.05, cy - ry * 0.3)
            ctx.set_line_width(max(0.6, rx * 0.04))
            col(ctx, '#ffffff', 0.7)
            ctx.stroke()
        elif kind == 'fedora':
            fill_ellipse(ctx, cx, cy - ry * 0.55, rx * 1.55, ry * 0.2, hcol)
            fill_rrect(ctx, cx - rx * 0.85, cy - ry * 1.35, rx * 1.7, ry * 0.85, rx * 0.3, hcol)
            rect(ctx, cx - rx * 0.85, cy - ry * 0.75, rx * 1.7, ry * 0.15, shade(hcol, 0.6))

    if back:
        return

    # ------------------------------------------------ face features
    fx = cx + fo * rx
    # expression params
    e = expr
    if talk:
        e = e
    if expr == 'pain':
        expr = 'pain'
    brow_tilt = {'pain': 0.4, 'happy': -0.05, 'neutral': 0, 'sad': 0.35, 'shock': -0.15, 'angry': -0.4,
                 'cheer': -0.1, 'talk': 0, 'serious': -0.15, 'worried': 0.3}.get(e, 0)
    brow_raise = {'shock': 0.1, 'happy': 0.03, 'cheer': 0.05, 'sad': 0.02, 'worried': 0.04}.get(e, 0)
    eye_open = {'pain': 0.12, 'shock': 1.25, 'angry': 0.8, 'sad': 0.85, 'happy': 0.9, 'cheer': 0.8, 'serious': 0.85}.get(e, 1.0)
    # blink
    bl = (t * 0.33 + phase * 0.37) % 1.0
    if bl < 0.045:
        eye_open *= 0.1
    ey = cy + ry * 0.04
    esx = rx * 0.38
    erx = rx * 0.21
    ery = ry * 0.125 * eye_open
    gx, gy = gaze if gaze else (fo * 1.2, 0)
    for k in (-1, 1):
        exx = fx + k * esx * (1 - abs(fo) * 0.35 * (1 if fo * k < 0 else -0.2))
        # white
        fill_ellipse(ctx, exx, ey, erx, max(ery, 0.3 * u), '#ffffff')
        if ery > 0.6 * u:
            ctx.save()
            ellipse(ctx, exx, ey, erx, ery)
            ctx.clip()
            ix = exx + gx * erx * 0.4
            iy = ey + gy * ery * 0.4
            fill_ellipse(ctx, ix, iy, erx * 0.55, erx * 0.55, P.eye)
            fill_ellipse(ctx, ix, iy, erx * 0.28, erx * 0.28, '#0b0b0b')
            fill_ellipse(ctx, ix - erx * 0.18, iy - erx * 0.2, erx * 0.12, erx * 0.12, '#ffffff')
            # upper lid shade
            rect(ctx, exx - erx, ey - ery * 1.1, erx * 2, ery * 0.35, skin_d, 0.5)
            ctx.restore()
        # upper lid line
        ctx.save()
        ctx.translate(exx, ey)
        ctx.scale(erx, max(ery, 0.3 * u))
        ctx.arc(0, 0, 1, 1.08 * PI, 1.92 * PI)
        ctx.restore()
        ctx.set_line_width(0.8 * u * (1.3 if P.lashes else 1))
        col(ctx, '#1a0f0a')
        ctx.stroke()
        if P.lashes:
            for j in range(3):
                a0 = 1.2 * PI + j * 0.25 * PI
                px_ = exx + math.cos(a0) * erx
                py_ = ey + math.sin(a0) * max(ery, 0.3 * u)
                line(ctx, px_, py_, px_ + math.cos(a0) * 1.2 * u, py_ + math.sin(a0) * 1.2 * u, 0.4 * u, '#1a0f0a')
        # brows
        by = cy - ry * (0.2 + brow_raise)
        inner = exx - k * erx * 0.9
        outer = exx + k * erx * 1.1
        bi = by + brow_tilt * ry * 0.12 * (1)
        bo = by - brow_tilt * ry * 0.05
        if e == 'sad' or e == 'worried':
            bi, bo = by - ry * 0.06, by + ry * 0.03
        ctx.move_to(inner, bi)
        ctx.curve_to(lerp(inner, outer, 0.4), min(bi, bo) - ry * 0.05, lerp(inner, outer, 0.7),
                     min(bi, bo) - ry * 0.04, outer, bo)
        ctx.set_line_width(1.5 * u * P.brow)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        col(ctx, '#d9d9d9' if P.hair == 'gray_short' and P.age > 0 else shade(P.hair_color if P.hair != 'bald' else '#1a1110', 0.9))
        ctx.stroke()
    if P.glasses:
        for k in (-1, 1):
            exx = fx + k * esx
            rrect(ctx, exx - erx * 1.35, ey - ry * 0.17, erx * 2.7, ry * 0.33, 1.2 * u)
            ctx.set_line_width(0.7 * u)
            col(ctx, '#222222')
            ctx.stroke()
        line(ctx, fx - esx + erx * 1.35, ey, fx + esx - erx * 1.35, ey, 0.6 * u, '#222222')
    # nose
    ny = cy + ry * 0.33
    nx = fx + fo * rx * 0.25
    ctx.move_to(nx - rx * 0.03, cy + ry * 0.05)
    ctx.curve_to(nx + fo * rx * 0.3, ny - ry * 0.05, nx + rx * 0.14 * (1 if fo >= 0 else -1), ny, nx, ny + ry * 0.05)
    ctx.set_line_width(0.7 * u)
    col(ctx, shade(skin, 0.68))
    ctx.stroke()
    ellipse(ctx, nx, ny, rx * 0.2, ry * 0.08)
    col(ctx, shade(skin, 0.9))
    ctx.fill()
    fill_ellipse(ctx, nx - rx * 0.1, ny + ry * 0.02, rx * 0.05, ry * 0.03, shade(skin, 0.5))
    fill_ellipse(ctx, nx + rx * 0.1, ny + ry * 0.02, rx * 0.05, ry * 0.03, shade(skin, 0.5))
    # facial hair
    bc = P.beard_color
    if P.facial in ('goatee', 'beard', 'mustache', 'gray_beard', 'stubble'):
        if P.facial in ('beard', 'gray_beard'):
            ctx.save()
            ctx.move_to(cx - rx * 0.86, cy + ry * 0.3)
            ctx.curve_to(cx - rx * 0.8, cy + ry * 1.12, cx + rx * 0.8, cy + ry * 1.12, cx + rx * 0.86, cy + ry * 0.3)
            ctx.line_to(cx + rx * 0.72, cy + ry * 0.62)
            ctx.curve_to(cx + rx * 0.45, cy + ry * 0.85, cx - rx * 0.45, cy + ry * 0.85, cx - rx * 0.72, cy + ry * 0.62)
            ctx.close_path()
            col(ctx, bc, 0.92)
            ctx.fill()
            ctx.restore()
        if P.facial == 'stubble':
            ctx.save()
            ctx.move_to(cx - rx * 0.8, cy + ry * 0.35)
            ctx.curve_to(cx - rx * 0.7, cy + ry * 1.05, cx + rx * 0.7, cy + ry * 1.05, cx + rx * 0.8, cy + ry * 0.35)
            ctx.close_path()
            col(ctx, bc, 0.25)
            ctx.fill()
            ctx.restore()
        if P.facial in ('goatee', 'beard', 'mustache', 'gray_beard'):
            # mustache
            ctx.move_to(fx - rx * 0.3, cy + ry * 0.58)
            ctx.curve_to(fx - rx * 0.2, cy + ry * 0.47, fx + rx * 0.2, cy + ry * 0.47, fx + rx * 0.3, cy + ry * 0.58)
            ctx.set_line_width(1.0 * u)
            col(ctx, bc)
            ctx.stroke()
        if P.facial == 'goatee':
            ctx.move_to(fx - rx * 0.16, cy + ry * 0.88)
            ctx.curve_to(fx - rx * 0.14, cy + ry * 1.02, fx + rx * 0.14, cy + ry * 1.02, fx + rx * 0.16, cy + ry * 0.88)
            ctx.close_path()
            col(ctx, bc)
            ctx.fill()
            line(ctx, fx - rx * 0.31, cy + ry * 0.6, fx - rx * 0.2, cy + ry * 0.86, 0.5 * u, bc, 0.8)
            line(ctx, fx + rx * 0.31, cy + ry * 0.6, fx + rx * 0.2, cy + ry * 0.86, 0.5 * u, bc, 0.8)
    # mouth
    my = cy + ry * 0.68
    mw = rx * 0.34
    lip = P.lips
    open_amt = 0
    if e in ('shock',):
        open_amt = 0.9
    elif e == 'pain':
        open_amt = 0.45
    elif e in ('cheer',):
        open_amt = 0.8
    elif e == 'talk' or talk:
        open_amt = 0.35 + 0.35 * abs(math.sin(t * 11 + phase))
    elif e == 'angry':
        open_amt = 0.25
    if open_amt > 0.05:
        if e == 'shock':
            fill_ellipse(ctx, fx, my + ry * 0.03, mw * 0.55, ry * 0.12 * open_amt + 0.5 * u, '#4a1414')
            ellipse(ctx, fx, my + ry * 0.03, mw * 0.55, ry * 0.12 * open_amt + 0.5 * u)
            ctx.set_line_width(1.0 * u)
            col(ctx, lip)
            ctx.stroke()
        else:
            ctx.save()
            ctx.move_to(fx - mw, my)
            ctx.curve_to(fx - mw * 0.5, my - ry * 0.03, fx + mw * 0.5, my - ry * 0.03, fx + mw, my)
            ctx.curve_to(fx + mw * 0.6, my + ry * 0.22 * open_amt, fx - mw * 0.6, my + ry * 0.22 * open_amt, fx - mw, my)
            ctx.close_path()
            col(ctx, '#4a1414')
            ctx.fill_preserve()
            ctx.clip()
            rect(ctx, fx - mw, my - ry * 0.05, mw * 2, ry * 0.07, '#ffffff')
            fill_ellipse(ctx, fx, my + ry * 0.2 * open_amt, mw * 0.5, ry * 0.07, '#c45a5a')
            ctx.restore()
            ctx.move_to(fx - mw, my)
            ctx.curve_to(fx - mw * 0.5, my - ry * 0.03, fx + mw * 0.5, my - ry * 0.03, fx + mw, my)
            ctx.curve_to(fx + mw * 0.6, my + ry * 0.22 * open_amt, fx - mw * 0.6, my + ry * 0.22 * open_amt, fx - mw, my)
            ctx.close_path()
            ctx.set_line_width(0.9 * u)
            col(ctx, lip)
            ctx.stroke()
    else:
        curve = {'happy': 0.09, 'neutral': 0.0, 'sad': -0.07, 'serious': -0.02, 'worried': -0.05,
                 'angry': -0.04}.get(e, 0.0)
        # upper lip
        ctx.move_to(fx - mw, my - curve * ry * 0.4)
        ctx.curve_to(fx - mw * 0.4, my - ry * 0.07, fx - mw * 0.1, my - ry * 0.06, fx, my - ry * 0.045)
        ctx.curve_to(fx + mw * 0.1, my - ry * 0.06, fx + mw * 0.4, my - ry * 0.07, fx + mw, my - curve * ry * 0.4)
        ctx.curve_to(fx + mw * 0.3, my + curve * ry * 0.9, fx - mw * 0.3, my + curve * ry * 0.9, fx - mw, my - curve * ry * 0.4)
        ctx.close_path()
        col(ctx, shade(lip, 0.85))
        ctx.fill()
        # lower lip
        ctx.move_to(fx - mw * 0.85, my - curve * ry * 0.3)
        ctx.curve_to(fx - mw * 0.4, my + ry * 0.11 + curve * ry * 0.5, fx + mw * 0.4, my + ry * 0.11 + curve * ry * 0.5,
                     fx + mw * 0.85, my - curve * ry * 0.3)
        ctx.curve_to(fx + mw * 0.3, my + curve * ry * 0.9, fx - mw * 0.3, my + curve * ry * 0.9, fx - mw * 0.85,
                     my - curve * ry * 0.3)
        ctx.close_path()
        col(ctx, lip)
        ctx.fill()
        # mouth line
        ctx.move_to(fx - mw, my - curve * ry * 0.4)
        ctx.curve_to(fx - mw * 0.3, my + curve * ry * 0.9, fx + mw * 0.3, my + curve * ry * 0.9, fx + mw, my - curve * ry * 0.4)
        ctx.set_line_width(0.6 * u)
        col(ctx, shade(lip, 0.55))
        ctx.stroke()
    acc = O.get('acc', ()) if O else ()
    if 'shades' in acc:
        for k in (-1, 1):
            exx = fx + k * esx
            rrect(ctx, exx - erx * 1.5, ey - ry * 0.2, erx * 3.0, ry * 0.36, 1.6 * u)
            col(ctx, '#0d0d12')
            ctx.fill()
            poly(ctx, [(exx - erx * 1.0, ey - ry * 0.16), (exx - erx * 0.5, ey - ry * 0.16), (exx - erx * 1.1, ey + ry * 0.12),
                       (exx - erx * 1.4, ey + ry * 0.12)], '#ffffff', 0.35)
        line(ctx, fx - esx + erx * 1.5, ey - ry * 0.08, fx + esx - erx * 1.5, ey - ry * 0.08, 0.9 * u, '#0d0d12')
        for k in (-1, 1):
            line(ctx, fx + k * (esx + erx * 1.5), ey - ry * 0.1, cx + k * rx * 0.98, ey - ry * 0.05, 0.8 * u, '#0d0d12')
    if 'cigar' in acc:
        mx_ = fx + rx * 0.3
        my_ = cy + ry * 0.7
        ctx.save()
        ctx.translate(mx_, my_)
        ctx.rotate(0.15)
        fill_rrect(ctx, 0, -0.9 * u, 6.5 * u, 1.8 * u, 0.8 * u, '#5a3a22')
        rect(ctx, 1.2 * u, -0.9 * u, 1.0 * u, 1.8 * u, '#c9a227')
        glow = 0.6 + 0.4 * math.sin(t * 4 + phase)
        fill_ellipse(ctx, 6.5 * u, 0, 0.6 * u, 0.9 * u, '#ff7a1a', glow)
        ctx.restore()
        for k in range(3):
            tt = (t * 0.35 + k / 3) % 1.0
            sx_ = mx_ + 7 * u + math.sin(tt * 6 + k) * 2 * u
            sy_ = my_ - tt * 14 * u
            fill_ellipse(ctx, sx_, sy_, (1 + tt * 2.5) * u, (0.8 + tt * 1.8) * u, '#d9d9d9', 0.35 * (1 - tt))
    # cheeks
    if e in ('happy', 'cheer'):
        for k in (-1, 1):
            fill_ellipse(ctx, fx + k * rx * 0.55, cy + ry * 0.42, rx * 0.16, ry * 0.07, '#ff7b7b', 0.18)
    if e in ('sad',):
        # tear
        tt = (t * 0.6 + phase) % 1.0
        fill_ellipse(ctx, fx - esx, ey + ry * 0.15 + tt * ry * 0.4, rx * 0.05, rx * 0.08, '#9fd3ff', 0.85 * (1 - tt))


# ---------------------------------------------------------------- crowd helper
def crowd_person(rng):
    skin = rng.choice(SKIN_TONES)
    hair = rng.choice(['short', 'fade', 'bald', 'long', 'curly', 'afro', 'bun', 'ponytail', 'cornrows', 'waves', 'locs'])
    female = hair in ('long', 'bun', 'ponytail') or (hair in ('curly', 'afro', 'locs') and rng.random() < 0.5)
    P = Person(skin, hair, rng.choice(HAIR_COLORS[:5]), female=female,
               facial=(None if female else rng.choice([None, None, 'goatee', 'mustache', 'stubble', 'beard'])),
               build=rng.uniform(0.95, 1.2))
    jac = rng.choice([None, None, '#1d3557', '#6a040f', '#2b2d42', '#3a5a40', '#7b2cbf', '#e76f51'])
    O = outfit(shirt=rng.choice(['#f1faee', '#e63946', '#457b9d', '#ffb703', '#2a9d8f', '#8338ec', '#fb5607', '#ffffff', '#111111']),
               pants=rng.choice(['#1d3557', '#2b2d42', '#3d405b', '#0b090a', '#5e548e']),
               shoes=rng.choice(['#e63946', '#ffffff', '#ffb703', '#06d6a0', '#118ab2', '#111111']),
               jacket=jac, sleeves=rng.choice(['short', 'long']),
               hat=rng.choice([None, None, None, ('cap', rng.choice(['#e63946', '#111111', '#1d3557'])),
                               ('beanie', rng.choice(['#ffb703', '#2a9d8f']))]) if not female else None,
               chain=rng.choice([None, None, 'gold']))
    if P.hair == 'long':
        P.hair = 'long_sidepart'
    O['tex'] = {}
    if rng.random() < 0.55:
        O['tex']['pants'] = 'denim'
    if not O['jacket'] and rng.random() < 0.3:
        O['tex']['shirt'] = 'hoodie'; O['sleeves'] = 'long'
        if rng.random() < 0.4:
            O['hood_up'] = True
    if O['hat'] and O['hat'][0] == 'cap':
        O['hat'] = (rng.choice(['cap', 'cap_back', 'cap_tilt']), O['hat'][1])
    return P, O


# ---------------------------------------------------------------- cars
def draw_car(ctx, x, y, L, color, facing=1, t=0.0, kind='sedan', speed=0.0, occupants=(),
             lights=True, brake=False, sirens=False, window_tint=0.25):
    """x = center, y = ground. facing +1 right. occupants: list of (P, O, seat_frac, facing, expr)."""
    hh = L * 0.30
    ctx.save()
    ctx.translate(x, y)
    s = facing
    # shadow
    fill_ellipse(ctx, 0, 0, L * 0.52, L * 0.035, '#000000', 0.45)
    body_c = color
    # lower body
    def X(v):
        return s * v * L
    body = [(-0.5, -0.06), (-0.5, -0.17), (-0.46, -0.21), (-0.25, -0.225), (-0.16, -0.37), (0.19, -0.372),
            (0.3, -0.225), (0.47, -0.205), (0.5, -0.15), (0.5, -0.06)]
    if kind == 'cadillac':
        body = [(-0.5, -0.06), (-0.5, -0.19), (-0.44, -0.215), (-0.23, -0.22), (-0.14, -0.36), (0.17, -0.36),
                (0.27, -0.22), (0.48, -0.21), (0.5, -0.15), (0.5, -0.06)]
    if kind == 'police':
        body = [(-0.5, -0.06), (-0.5, -0.17), (-0.46, -0.21), (-0.22, -0.225), (-0.14, -0.33), (0.16, -0.335),
                (0.27, -0.225), (0.47, -0.205), (0.5, -0.15), (0.5, -0.06)]
    pts = [(X(a), b * L) for a, b in body]
    poly(ctx, pts, body_c)
    # window area (cabin glass)
    win = [(-0.145, -0.355), (0.175, -0.357), (0.265, -0.228), (-0.225, -0.228)]
    if kind == 'cadillac':
        win = [(-0.13, -0.345), (0.16, -0.345), (0.245, -0.225), (-0.21, -0.225)]
    wpts = [(X(a), b * L) for a, b in win]
    poly(ctx, wpts, '#26303f')
    # occupants inside window
    if occupants:
        ctx.save()
        poly(ctx, wpts)
        ctx.clip()
        for occ in occupants:
            P, O, seat, fc, ex = occ[:5]
            dy = occ[5] if len(occ) > 5 else 0.0
            act = occ[6] if len(occ) > 6 else 'stand'
            px = X(seat)
            ph = L * 0.34
            draw_person(ctx, P, O, px, -0.292 * L + ph * 0.915 + dy * L, ph, facing=fc, t=t, action=act, expr=ex,
                        upper_only=True)
        ctx.restore()
    poly(ctx, wpts, '#9fc3e6', window_tint)
    # glass highlight
    ctx.save()
    poly(ctx, wpts)
    ctx.clip()
    off = (t * 0.2) % 1.0
    poly(ctx, [(X(-0.3 + off * 0.6), -0.34 * L), (X(-0.24 + off * 0.6), -0.34 * L), (X(-0.32 + off * 0.6), -0.2 * L),
               (X(-0.38 + off * 0.6), -0.2 * L)], '#ffffff', 0.25)
    ctx.restore()
    # pillar between doors
    line(ctx, X(0.03), -0.36 * L, X(0.035), -0.228 * L, L * 0.012, shade(body_c, 0.7))
    # door lines & handles
    line(ctx, X(0.03), -0.225 * L, X(0.03), -0.08 * L, L * 0.003, shade(body_c, 0.6))
    line(ctx, X(-0.22), -0.225 * L, X(-0.24), -0.08 * L, L * 0.003, shade(body_c, 0.6))
    for hxp in (-0.06, 0.18):
        fill_rrect(ctx, X(hxp) - L * 0.015, -0.19 * L, L * 0.03, L * 0.008, L * 0.003, shade(body_c, 1.4))
    # trim stripe
    line(ctx, X(-0.49), -0.15 * L, X(0.49), -0.15 * L, L * 0.006, shade(body_c, 1.35), 0.7)
    # body highlight
    line(ctx, X(-0.45), -0.205 * L, X(0.45), -0.2 * L, L * 0.006, '#ffffff', 0.25)
    # headlight & taillight
    fill_rrect(ctx, X(0.485) - L * 0.02, -0.18 * L, L * 0.035, L * 0.03, L * 0.008, '#fff7cc')
    tl_c = '#ff2a2a' if brake else '#b3001b'
    fill_rrect(ctx, X(-0.5) - L * 0.0, -0.18 * L, L * 0.02 * s if s > 0 else L * 0.02, L * 0.03, L * 0.005, tl_c)
    if brake:
        radial_glow(ctx, X(-0.5), -0.165 * L, L * 0.08, '#ff2a2a', 0.5)
    if lights:
        # beam
        g = cairo.LinearGradient(X(0.5), 0, X(1.1), 0)
        g.add_color_stop_rgba(0, 1, 0.97, 0.8, 0.35)
        g.add_color_stop_rgba(1, 1, 0.97, 0.8, 0.0)
        poly(ctx, [(X(0.5), -0.17 * L), (X(1.15), -0.25 * L), (X(1.15), -0.02 * L), (X(0.5), -0.15 * L)])
        ctx.set_source(g)
        ctx.fill()
    if kind == 'bmw':
        # kidney grille hint
        fill_rrect(ctx, X(0.493) - L * 0.006, -0.165 * L, L * 0.012, L * 0.04, L * 0.004, '#9aa0a6')
    if kind == 'cadillac':
        line(ctx, X(-0.5), -0.11 * L, X(0.5), -0.11 * L, L * 0.01, '#c9ccd1')
    if kind == 'police':
        rect(ctx, X(-0.3) if s > 0 else X(0.3), -0.2 * L, 0.6 * L, 0.06 * L, '#ffffff')
        bar_x = X(0.0)
        on = int(t * 6) % 2
        fill_rrect(ctx, bar_x - L * 0.08, -0.395 * L, L * 0.08, L * 0.025, L * 0.006, '#ff1f3d' if on else '#661020')
        fill_rrect(ctx, bar_x, -0.395 * L, L * 0.08, L * 0.025, L * 0.006, '#1f6dff' if not on else '#102866')
        radial_glow(ctx, bar_x - L * 0.04 if on else bar_x + L * 0.04, -0.35 * L, L * 0.3,
                    '#ff1f3d' if on else '#1f6dff', 0.45)
    # wheels
    for wx in (-0.32, 0.32):
        cxw = X(wx)
        r = L * 0.075
        fill_ellipse(ctx, cxw, -r * 0.95, r * 1.18, r * 1.1, shade(body_c, 0.45))
        fill_ellipse(ctx, cxw, -r * 0.95, r, r, '#111111')
        fill_ellipse(ctx, cxw, -r * 0.95, r * 0.6, r * 0.6, '#b8bec6')
        ang = -s * speed * t / r
        for k in range(5):
            a = ang + k * 2 * PI / 5
            line(ctx, cxw, -r * 0.95, cxw + math.cos(a) * r * 0.55, -r * 0.95 + math.sin(a) * r * 0.55, r * 0.1, '#6c737c')
        fill_ellipse(ctx, cxw, -r * 0.95, r * 0.15, r * 0.15, '#e8ecf1')
    ctx.restore()
    return [(x + px, y + py) for px, py in wpts]


# ---------------------------------------------------------------- frame chrome
THEME = dict(gold='#f2c14e', red='#c1121f', black='#0b0b0b', white='#fdf0d5')


MARQUEE_COLORS = ['#ff3d8b', '#3ae0ff', '#ffd60a', '#06d6a0', '#ff7a1a', '#c77dff', '#ffffff', '#ff4d4d']


def marquee(ctx, w, h, inset, size, t=0.0, speed=90.0, word='gangstashorts', sep='  •  ', inset_y=None):
    """Draw `word` repeating around a rectangle (clockwise), each letter a different color."""
    iy = inset if inset_y is None else inset_y
    x0, y0, x1, y1 = inset, iy, w - inset, h - iy
    per = 2 * (x1 - x0) + 2 * (y1 - y0)
    set_font(ctx, size, True)
    unit = word + sep
    adv = [ctx.text_extents(ch).x_advance if ch != ' ' else size * 0.35 for ch in unit]
    ulen = sum(adv)
    reps = max(1, int(per // ulen))
    scale = per / (reps * ulen)
    pos = (t * speed) % per
    k = 0
    for r in range(reps):
        for i, ch in enumerate(unit):
            a = adv[i] * scale
            sp = (pos + (r * ulen + sum(adv[:i])) * scale) % per
            if sp < x1 - x0:
                px, py, ang = x0 + sp, y0, 0
            elif sp < (x1 - x0) + (y1 - y0):
                px, py, ang = x1, y0 + sp - (x1 - x0), PI / 2
            elif sp < 2 * (x1 - x0) + (y1 - y0):
                px, py, ang = x1 - (sp - (x1 - x0) - (y1 - y0)), y1, PI
            else:
                px, py, ang = x0, y1 - (sp - 2 * (x1 - x0) - (y1 - y0)), 3 * PI / 2
            if ch.strip():
                ctx.save()
                ctx.translate(px, py)
                ctx.rotate(ang)
                c = MARQUEE_COLORS[(i + int(t * 3)) % len(MARQUEE_COLORS)] if ch != '•' else '#ffffff'
                ext = ctx.text_extents(ch)
                ctx.move_to(-ext.x_advance / 2, size * 0.36)
                ctx.text_path(ch)
                ctx.set_line_width(max(2.0, size * 0.16))
                ctx.set_line_join(cairo.LINE_JOIN_ROUND)
                col(ctx, '#000000')
                ctx.stroke_preserve()
                col(ctx, c)
                ctx.fill()
                ctx.restore()
            k += 1


def border(ctx, t, theme=THEME, loop_text=True):
    if loop_text == 'flush':
        return border_flush(ctx, t, theme, sy=FLUSH['sy'])
    if loop_text:
        return border_marquee(ctx, t, theme)
    return border_classic(ctx, t, theme)


SAFE_X = 128      # centre of the side bands: inside the area phones show (TikTok/Reels/Shorts crop ~97 px per side)
SAFE_Y = 52


def border_marquee(ctx, t, theme=THEME):
    """Phone-safe looping border: translucent dark bands with gold edges and big outlined letters."""
    g, r = theme['gold'], theme['red']
    bw = 60
    bands = [(SAFE_X - bw / 2, 0, bw, H), (W - SAFE_X - bw / 2, 0, bw, H),
             (0, SAFE_Y - bw / 2, W, bw), (0, H - SAFE_Y - bw / 2, W, bw)]
    for (x, y, w_, h_) in bands:
        rect(ctx, x, y, w_, h_, '#000000', 0.72)
    for (x0, y0, x1, y1) in ((SAFE_X - bw / 2, 0, SAFE_X - bw / 2, H), (SAFE_X + bw / 2, 0, SAFE_X + bw / 2, H),
                             (W - SAFE_X - bw / 2, 0, W - SAFE_X - bw / 2, H), (W - SAFE_X + bw / 2, 0, W - SAFE_X + bw / 2, H),
                             (0, SAFE_Y - bw / 2, W, SAFE_Y - bw / 2), (0, SAFE_Y + bw / 2, W, SAFE_Y + bw / 2),
                             (0, H - SAFE_Y - bw / 2, W, H - SAFE_Y - bw / 2), (0, H - SAFE_Y + bw / 2, W, H - SAFE_Y + bw / 2)):
        line(ctx, x0, y0, x1, y1, 4, g, cap=cairo.LINE_CAP_BUTT)
    for (x0, y0, x1, y1) in ((SAFE_X + bw / 2 + 5, 0, SAFE_X + bw / 2 + 5, H), (W - SAFE_X - bw / 2 - 5, 0, W - SAFE_X - bw / 2 - 5, H)):
        line(ctx, x0, y0, x1, y1, 3, r, cap=cairo.LINE_CAP_BUTT)
    marquee(ctx, W, H, SAFE_X, 40, t, inset_y=SAFE_Y)
    for cx_, cy_ in ((SAFE_X, SAFE_Y), (W - SAFE_X, SAFE_Y), (SAFE_X, H - SAFE_Y), (W - SAFE_X, H - SAFE_Y)):
        star(ctx, cx_, cy_, 36, 15, 8, t * 0.8, g)
        fill_ellipse(ctx, cx_, cy_, 13, 13, r)


FLUSH = {'sy': 90}


def border_flush(ctx, t, theme=THEME, sx=158, sy=90):
    """Solid border from the frame edge inward; looping letters sit inside the phone-visible part."""
    g, r, k = theme['gold'], theme['red'], theme['black']
    ctx.save()
    ctx.rectangle(0, 0, W, H)
    rrect(ctx, sx, sy, W - 2 * sx, H - 2 * sy, 22)
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    col(ctx, k)
    ctx.fill()
    ctx.restore()
    # gold edge right on the frame + inner gold/red trims
    ctx.rectangle(3, 3, W - 6, H - 6)
    ctx.set_line_width(6)
    col(ctx, g)
    ctx.stroke()
    rrect(ctx, sx - 8, sy - 8, W - 2 * (sx - 8), H - 2 * (sy - 8), 26)
    ctx.set_line_width(4)
    col(ctx, r)
    ctx.stroke()
    rrect(ctx, sx, sy, W - 2 * sx, H - 2 * sy, 22)
    ctx.set_line_width(4)
    col(ctx, g)
    ctx.stroke()
    marquee(ctx, W, H, 124, 40, t, inset_y=46)
    for cx_, cy_ in ((124, 46), (W - 124, 46), (124, H - 46), (W - 124, H - 46)):
        star(ctx, cx_, cy_, 34, 14, 8, t * 0.8, g)
        fill_ellipse(ctx, cx_, cy_, 12, 12, r)


def border_classic(ctx, t, theme=THEME):
    g, r, k = theme['gold'], theme['red'], theme['black']
    m = 22
    # outer frame
    ctx.save()
    ctx.rectangle(0, 0, W, H)
    rrect(ctx, m + 18, m + 18, W - 2 * (m + 18), H - 2 * (m + 18), 26)
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    col(ctx, k)
    ctx.fill()
    ctx.restore()
    # gold & red bands
    rrect(ctx, m, m, W - 2 * m, H - 2 * m, 34)
    ctx.set_line_width(10)
    col(ctx, g)
    ctx.stroke()
    rrect(ctx, m + 14, m + 14, W - 2 * (m + 14), H - 2 * (m + 14), 28)
    ctx.set_line_width(5)
    col(ctx, r)
    ctx.stroke()
    rrect(ctx, m + 24, m + 24, W - 2 * (m + 24), H - 2 * (m + 24), 24)
    ctx.set_line_width(2.5)
    col(ctx, g)
    ctx.stroke()
    # moving diamonds along band
    per = 2 * (W + H) - 8 * m
    n = 26
    for i in range(n):
        d = ((i / n) + t * 0.05) % 1.0 * per
        if d < W - 2 * m:
            px, py = m + d, m
        elif d < W - 2 * m + H - 2 * m:
            px, py = W - m, m + d - (W - 2 * m)
        elif d < 2 * (W - 2 * m) + H - 2 * m:
            px, py = W - m - (d - (W - 2 * m + H - 2 * m)), H - m
        else:
            px, py = m, H - m - (d - (2 * (W - 2 * m) + H - 2 * m))
        star(ctx, px, py, 9, 4, 4, PI / 4, r if i % 2 else '#ffffff')
    # corner medallions
    for cx_, cy_ in ((m + 6, m + 6), (W - m - 6, m + 6), (m + 6, H - m - 6), (W - m - 6, H - m - 6)):
        star(ctx, cx_, cy_, 30, 13, 8, t * 0.8, g)
        fill_ellipse(ctx, cx_, cy_, 11, 11, r)
        sparkle(ctx, cx_, cy_, 8 + 3 * math.sin(t * 5), '#ffffff')


TITLE_Y = {'y': 150}


def title_bar(ctx, s, t, y=None, appear=0.0):
    y = TITLE_Y['y'] if y is None else y
    p = ease_out_back(clamp((t - appear) / 0.5))
    sz = fit_size(ctx, s, 760, 58)
    tw = text_w(ctx, s, sz) + 90
    ctx.save()
    ctx.translate(W / 2, y)
    ctx.scale(p, p)
    fill_rrect(ctx, -tw / 2 + 6, -48 + 8, tw, 96, 48, '#000000', 0.5)
    fill_rrect(ctx, -tw / 2, -48, tw, 96, 48, THEME['black'])
    rrect(ctx, -tw / 2, -48, tw, 96, 48)
    ctx.set_line_width(5)
    col(ctx, THEME['gold'])
    ctx.stroke()
    rrect(ctx, -tw / 2 + 9, -39, tw - 18, 78, 39)
    ctx.set_line_width(2)
    col(ctx, THEME['red'])
    ctx.stroke()
    text(ctx, s, 0, 0, sz, THEME['gold'], outline='#000000', ow=3)
    ctx.restore()


def trivia_badge(ctx, t, x=180, y=262):
    p = ease_out_back(clamp(t / 0.6))
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(p, p)
    ctx.rotate(-0.18 + 0.05 * math.sin(t * 3))
    star(ctx, 0, 0, 92, 70, 16, t * 0.6, THEME['red'])
    star(ctx, 0, 0, 80, 62, 16, -t * 0.6, THEME['gold'])
    fill_ellipse(ctx, 0, 0, 60, 60, THEME['black'])
    text(ctx, 'TRIVIA', 0, 0, 30, THEME['gold'])
    ctx.restore()


# ---------------------------------------------------------------- subtitles
def build_sub_lines(words, max_words=4, max_chars=22):
    lines = []
    cur = []
    for i, w in enumerate(words):
        cur.append(i)
        txt = ' '.join(words[j]['w'] for j in cur)
        end_punct = w['w'][-1] in '.,?!' and not w['w'].endswith('"Keffe')
        nxt = words[i + 1]['w'] if i + 1 < len(words) else ''
        keep_together = w['w'] in ('"Keffe',) or nxt.startswith('D"')
        if (end_punct or len(cur) >= max_words or len(txt) >= max_chars) and not keep_together:
            lines.append(cur)
            cur = []
    if cur:
        lines.append(cur)
    out = []
    for k, idx in enumerate(lines):
        s = words[idx[0]]['s'] - 0.05
        e = words[idx[-1]]['e'] + 0.35
        if k + 1 < len(lines):
            e = min(e, words[lines[k + 1][0]]['s'] - 0.03)
        out.append(dict(idx=idx, s=max(0, s), e=e))
    return out


def clean_word(w):
    return w.replace('"', '')


def subtitles(ctx, words, lines, tg, y=1428):
    cur = None
    for ln in lines:
        if ln['s'] <= tg < ln['e']:
            cur = ln
            break
    if not cur:
        return
    ws = [clean_word(words[i]['w']) for i in cur['idx']]
    size = 66
    full = ' '.join(ws)
    size = fit_size(ctx, full, 720, size)
    total = text_w(ctx, full, size)
    sp = text_w(ctx, ' ', size)
    pop = ease_out_back(clamp((tg - cur['s']) / 0.18))
    ctx.save()
    ctx.translate(W / 2, y)
    ctx.scale(0.85 + 0.15 * pop, 0.85 + 0.15 * pop)
    pad = 34
    fill_rrect(ctx, -total / 2 - pad, -size * 0.85, total + 2 * pad, size * 1.7, 30, '#000000', 0.72)
    rrect(ctx, -total / 2 - pad, -size * 0.85, total + 2 * pad, size * 1.7, 30)
    ctx.set_line_width(3)
    col(ctx, THEME['gold'], 0.9)
    ctx.stroke()
    x = -total / 2
    for i, wd in zip(cur['idx'], ws):
        active = words[i]['s'] - 0.02 <= tg
        c = THEME['gold'] if (words[i]['s'] <= tg < words[i]['e'] + 0.12) else ('#ffffff' if active else '#d0d0d0')
        wv = text(ctx, wd, x, 0, size, c, align='left', outline='#000000', ow=5)
        x += wv + sp
    ctx.restore()
