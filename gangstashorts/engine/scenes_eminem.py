"""Scenes for: content Eminem / Rihanna / Jay-Z rumor (debunk)."""
import random
from engine import *

PREFIX = 'gangstashorts_eminem_rihanna'
# theme: hot pink + silver + black
THEME.update(gold='#ff3d8b', red='#c9d0da', black='#0b0b10')

RIHANNA = Person('#b37a4c', 'long_sidepart', '#1a1110', female=True, lashes=True, earrings='stud_gold', eye='#5a7a3a')
EMINEM = Person('#f0c8a8', 'buzz', '#5a3b22', facial='stubble', beard_color='#6b4a2b', eye='#3a6ea5', build=1.05)
JAYZ = Person('#5a3424', 'edgeup', '#0d0907', facial='stubble', build=1.1)
LAREID = Person('#4a2a1c', 'bald', facial='goatee', beard_color='#9a9a9a', glasses=True, build=1.15)

O_RI_2005 = outfit(shirt='#f7f3ea', pants='#2b4c7e', shoes='#ffffff', sole='#ff3d8b', chain='gold', pendant='RIHANNA',
                   sleeves='short')
O_RI_STAGE = outfit(shirt='#ffd60a', pants='#ffd60a', shoes='#ffd60a', dress='#ffd60a', chain='gold', pendant='RIHANNA')
O_RI_2010 = outfit(shirt='#1b1b22', jacket='#7a1f3d', pants='#111', shoes='#c1121f', chain='gold', pendant='RIHANNA')
O_EM_2010 = outfit(shirt='#e9e9e9', jacket='#2b2d42', pants='#1d3557', shoes='#ffffff', sole='#c1121f',
                   hat=('cap', '#111111'), chain='silver', pendant='EMINEM', watch=True)
O_EM_2013 = outfit(shirt='#111111', jacket='#3d405b', pants='#111', shoes='#e5e5e5', hat=('beanie', '#6c757d'),
                   chain='silver', pendant='EMINEM')
O_RI_2013 = outfit(shirt='#f1f1f1', jacket='#111', pants='#111', shoes='#ff3d8b', chain='gold', pendant='RIHANNA')
O_JAY = outfit(shirt='#111111', jacket='#2b2b2b', pants='#1a1a1a', shoes='#ffffff', chain='gold', pendant='JAY-Z',
               watch=True)
O_REID = outfit(shirt='#e8e8e8', jacket='#5a1a2a', pants='#222', shoes='#111', tag='L.A. REID', tie='#111')
for _o, _t in ((O_RI_2005, {'pants': 'denim'}), (O_RI_STAGE, {'dress': 'satin', 'shirt': 'satin'}),
               (O_RI_2010, {'jacket': 'leather'}), (O_EM_2010, {'pants': 'denim', 'jacket': 'leather'}),
               (O_EM_2013, {}), (O_RI_2013, {'jacket': 'leather'}), (O_JAY, {'jacket': 'wool'}), (O_REID, {'jacket': 'wool'})):
    _o['tex'] = _t
O_EM_2013['hood'] = True
O_RI_STAGE['pants'] = '#b37a4c'
O_RI_STAGE['heels'] = True


def chip(ctx, s, x, y, t, appear=0.0, bg='#0b0b10', fg=None, size=32):
    p = ease_out_back(clamp((t - appear) / 0.4))
    if p <= 0:
        return
    fg = fg or THEME['gold']
    w = text_w(ctx, s, size) + 44
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(p, p)
    fill_rrect(ctx, -w / 2, -30, w, 60, 30, bg)
    rrect(ctx, -w / 2, -30, w, 60, 30)
    ctx.set_line_width(3)
    col(ctx, THEME['gold'])
    ctx.stroke()
    text(ctx, s, 0, 0, size, fg)
    ctx.restore()


def stamp(ctx, s, x, y, t, appear, size=86, c='#e01e37', rot=-0.12):
    if t < appear:
        return
    p = ease_out_back(clamp((t - appear) / 0.3))
    ctx.save()
    ctx.translate(x, y)
    sc = 1.6 - 0.6 * p
    ctx.scale(sc, sc)
    ctx.rotate(rot)
    w = text_w(ctx, s, size) + 60
    rrect(ctx, -w / 2, -size * 0.75, w, size * 1.5, 16)
    ctx.set_line_width(10)
    col(ctx, c, min(1, p))
    ctx.stroke()
    text(ctx, s, 0, 0, size, c, a=min(1, p))
    ctx.restore()


def notes(ctx, x, y, t, n=4, c='#ff3d8b'):
    for k in range(n):
        tt = (t * 0.7 + k / n) % 1.0
        nx = x + math.sin(tt * 6 + k) * 40 + k * 10
        ny = y - tt * 260
        a = 1 - tt
        fill_ellipse(ctx, nx, ny, 13, 10, c, a)
        line(ctx, nx + 12, ny, nx + 12, ny - 42, 4, c, a)
        line(ctx, nx + 12, ny - 42, nx + 28, ny - 32, 4, c, a)


def silhouettes_post(ctx, x, y, w, h, t):
    """Viral-post image: three shadowed silhouettes (no faces)."""
    vgrad(ctx, x, y, w, h, [(0, '#2b0a3d'), (1, '#0b0b10')])
    for k, (fx, hh, hair) in enumerate(((0.22, 0.95, 'cap'), (0.5, 0.88, 'long'), (0.78, 1.0, 'short'))):
        cx = x + fx * w
        base = y + h
        hd = h * 0.17 * hh
        cy = base - h * 0.62 * hh
        fill_rrect(ctx, cx - w * 0.12, cy + hd * 1.1, w * 0.24, base - cy, 20, '#050507')
        if hair == 'long':
            fill_rrect(ctx, cx - hd * 1.15, cy - hd * 0.8, hd * 2.3, hd * 2.6, hd, '#050507')
        fill_ellipse(ctx, cx, cy, hd * 0.85, hd, '#050507')
        if hair == 'cap':
            fill_ellipse(ctx, cx + hd * 0.4, cy - hd * 0.55, hd * 1.1, hd * 0.25, '#050507')
        # rim light
        ctx.arc(cx, cy, hd * 0.95, 1.1 * PI, 1.9 * PI)
        ctx.set_line_width(3)
        col(ctx, '#ff3d8b', 0.8)
        ctx.stroke()


# ================================================================ S1 subway viral post
def scene1(ctx, t, tg):
    sway = math.sin(t * 2.2) * 3
    ctx.save()
    ctx.translate(sway, 0)
    vgrad(ctx, -10, 0, W + 20, H, [(0, '#c9ced6'), (1, '#9aa2ad')])
    # windows with tunnel streaks
    for wx in (60, 560):
        fill_rrect(ctx, wx, 430, 460, 330, 26, '#10131a')
        ctx.save()
        rrect(ctx, wx, 430, 460, 330, 26)
        ctx.clip()
        for k in range(7):
            sx = wx + ((k * 170 - t * 1400) % 700) - 120
            line(ctx, sx, 470 + k * 38, sx + 160, 470 + k * 38, 6, '#ffd27a', 0.7)
        ctx.restore()
        rrect(ctx, wx, 430, 460, 330, 26)
        ctx.set_line_width(10)
        col(ctx, '#7a828e')
        ctx.stroke()
    # ad strip
    fill_rrect(ctx, 70, 300, 940, 90, 10, '#ffffff')
    text(ctx, 'NEXT STOP: 125 ST', 540, 345, 40, '#e01e37')
    # handrail & straps
    line(ctx, 0, 410, W, 410, 10, '#d9dde3')
    for k in range(6):
        sx = 90 + k * 180
        a = 0.12 * math.sin(t * 2.2 + k * 0.3)
        ex_, ey_ = sx + math.sin(a) * 90, 410 + math.cos(a) * 90
        line(ctx, sx, 410, ex_, ey_, 5, '#3a3a3a')
        ctx.arc(ex_, ey_ + 18, 18, 0, 2 * PI)
        ctx.set_line_width(5)
        col(ctx, '#ffd60a')
        ctx.stroke()
    # vertical poles
    for px_ in (300, 780):
        line(ctx, px_, 410, px_, 1500, 12, '#e6e9ee')
    # seat bench & seated passengers (upper bodies)
    rng = random.Random(31)
    for k, x in enumerate((150, 420, 670, 930)):
        P, O = crowd_person(rng)
        O['hat'] = None
        draw_person(ctx, P, O, x, 1370, 520, 'front', t, 'phone', 'neutral' if k != 2 else 'shock', phase=k,
                    upper_only=True, gaze=(0, 1))
    fill_rrect(ctx, 40, 1130, 1000, 70, 20, '#2a6f97')
    rect(ctx, 40, 1190, 1000, 260, '#1f5576')
    # floor
    rect(ctx, -10, 1450, W + 20, H - 1450, '#5b5f66')
    for k in range(14):
        fill_ellipse(ctx, 60 + k * 75, 1600 + (k % 3) * 60, 18, 6, '#4a4e55')
    ctx.restore()
    # big phone with viral post
    p = ease_out_back(clamp((t - 0.5) / 0.5))
    ctx.save()
    ctx.translate(540, 930)
    ctx.scale(p * 0.8, p * 0.8)
    ctx.rotate(-0.04 + 0.01 * math.sin(t * 2))
    fill_rrect(ctx, -230, -330, 460, 640, 46, '#111115')
    fill_rrect(ctx, -210, -300, 420, 590, 30, '#ffffff')
    fill_ellipse(ctx, -170, -260, 22, 22, '#ff3d8b')
    text(ctx, 'VIRAL POST • 2.4M SHARES', -135, -262, 22, '#111', align='left')
    text(ctx, 'EMINEM SAVED RIHANNA', 0, -200, 34, '#111')
    text(ctx, 'FROM JAY-Z?!', 0, -158, 34, '#e01e37')
    silhouettes_post(ctx, -190, -125, 380, 260, t)
    likes = int(lerp(1200, 2400000, ease((t - 1.0) / 4.0)))
    lk = f'{likes / 1e6:.1f}M' if likes >= 1e6 else f'{likes / 1e3:.0f}K'
    fill_ellipse(ctx, -160, 175, 16, 16, '#e01e37')
    text(ctx, f'{lk} likes', -130, 175, 26, '#111', align='left')
    text(ctx, 'shares ↑', 120, 175, 24, '#555')
    for k in range(3):
        rect(ctx, -180, 215 + k * 22, 300 - k * 60, 10, '#d0d4da')
    ctx.restore()
    stamp(ctx, 'NO PROOF', 560, 930, t, 5.4, size=96)
    # hook panel
    p2 = ease_out_back(clamp((t - 0.2) / 0.5))
    ctx.save()
    ctx.translate(540, 430)
    ctx.scale(p2, p2)
    fill_rrect(ctx, -450, -120, 900, 240, 30, '#0b0b10', 0.9)
    rrect(ctx, -450, -120, 900, 240, 30)
    ctx.set_line_width(5)
    col(ctx, THEME['gold'])
    ctx.stroke()
    text(ctx, 'THE VIRAL STORY THAT', 0, -66, 46, '#ffffff', outline='#000', ow=4)
    text(ctx, 'EMINEM SAVED RIHANNA', 0, -4, 52, THEME['gold'], outline='#000', ow=4)
    text(ctx, 'FROM JAY-Z HAS NO PROOF', 0, 60, 46, '#ffffff', outline='#000', ow=4)
    ctx.restore()


# ================================================================ S2 audition 2005
def nyc_window(ctx, x, y, w, h, t, night=1.0, lights_off=0.0):
    ctx.save()
    rrect(ctx, x, y, w, h, 8)
    ctx.clip()
    vgrad(ctx, x, y, w, h, [(0, mix('#0a1030', '#26406e', 1 - night)), (1, mix('#2a1d4a', '#ff9e6d', 1 - night))])
    rng = random.Random(8)
    bx = x
    while bx < x + w:
        bw = rng.uniform(40, 90)
        bh = rng.uniform(h * 0.3, h * 0.85)
        rect(ctx, bx, y + h - bh, bw, bh, '#151a33')
        for wy in range(int(y + h - bh + 10), int(y + h - 8), 16):
            for wx in range(int(bx + 6), int(bx + bw - 8), 12):
                if rng.random() < 0.6 and rng.random() > lights_off:
                    rect(ctx, wx, wy, 6, 8, '#ffd56b', 0.8)
        bx += bw + 4
    # spire (generic skyscraper)
    sx = x + w * 0.62
    poly(ctx, [(sx - 30, y + h), (sx - 22, y + h * 0.35), (sx - 8, y + h * 0.25), (sx, y + h * 0.05),
               (sx + 8, y + h * 0.25), (sx + 22, y + h * 0.35), (sx + 30, y + h)], '#1d2340')
    radial_glow(ctx, sx, y + h * 0.06, 20, '#ff3d3d', 0.8 if int(t * 2) % 2 else 0.3)
    ctx.restore()
    rrect(ctx, x, y, w, h, 8)
    ctx.set_line_width(12)
    col(ctx, '#2b2b33')
    ctx.stroke()
    line(ctx, x + w / 2, y, x + w / 2, y + h, 8, '#2b2b33')


def scene2(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1250, [(0, '#2a2530'), (1, '#3c3340')])
    nyc_window(ctx, 80, 250, 920, 430, t)
    # platinum plaques
    for k, px_ in enumerate((90, 330, 750)):
        fill_rrect(ctx, px_, 720, 200, 150, 8, '#1a1a1a')
        fill_ellipse(ctx, px_ + 70, 795, 52, 52, '#d9dde3')
        fill_ellipse(ctx, px_ + 70, 795, 16, 16, '#888')
        rect(ctx, px_ + 135, 760, 50, 70, '#ccc', 0.5)
    fill_rrect(ctx, 540, 720, 190, 70, 8, '#111')
    text(ctx, 'DEF JAM', 635, 755, 34, '#ffffff')
    # floor
    vgrad(ctx, 0, 1050, W, H - 1050, [(0, '#5a4636'), (1, '#2a2019')])
    # execs seated behind desk on the left, facing right toward Rihanna
    draw_person(ctx, LAREID, O_REID, 140, 1430, 560, 'r', t, 'stand', 'serious', phase=0.4, upper_only=True,
                gaze=(1, 0))
    draw_person(ctx, JAYZ, O_JAY, 360, 1430, 580, 'r', t, 'stand', 'happy' if t > 4 else 'neutral', upper_only=True,
                gaze=(1, 0))
    fill_rrect(ctx, 20, 1130, 520, 60, 8, '#4a2e1a')
    rect(ctx, 40, 1190, 480, 260, '#3a2414')
    fill_rrect(ctx, 80, 1100, 120, 34, 6, '#f5f1e6')
    # Rihanna singing, facing the execs
    draw_person(ctx, RIHANNA, O_RI_2005, 790, 1400, 650, 'l', t, 'idle_talk', 'talk', talk=True, gaze=(-1, 0))
    notes(ctx, 700, 760, t)
    chip(ctx, 'NEW YORK • 2005', 840, 700, t, 0.3)
    # Barbados postcard when the word is spoken (t ~ 2.6)
    if 2.3 < t < 6.0:
        p = ease_out_back(clamp((t - 2.3) / 0.4))
        ctx.save()
        ctx.translate(820, 980)
        ctx.scale(p, p)
        ctx.rotate(0.06)
        fill_rrect(ctx, -150, -80, 300, 160, 12, '#ffffff')
        vgrad(ctx, -138, -68, 276, 100, [(0, '#3fb6e8'), (1, '#9be3ff')])
        rect(ctx, -138, 10, 276, 22, '#f4d58d')
        line(ctx, 80, 30, 90, -40, 6, '#6b4a2b')
        for k in range(5):
            a = -PI / 2 + (k - 2) * 0.5
            line(ctx, 90, -40, 90 + math.cos(a) * 40, -40 + math.sin(a) * 18 + 10, 6, '#2d6a4f')
        text(ctx, 'FROM BARBADOS', 0, 58, 26, '#e01e37')
        ctx.restore()


# ================================================================ S3 3 a.m. contract
def scene3(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1250, [(0, '#1b1824'), (1, '#2b2433')])
    nyc_window(ctx, 560, 280, 440, 380, t, night=1.0, lights_off=clamp(t / 6.5) * 0.8)
    # wall clock: from 11 PM to 3 AM, lands on 3:00 at t ~ 6.0
    cx_, cy_ = 280, 470
    fill_ellipse(ctx, cx_, cy_, 150, 150, '#f5f1e6')
    ctx.arc(cx_, cy_, 150, 0, 2 * PI)
    ctx.set_line_width(12)
    col(ctx, '#111')
    ctx.stroke()
    for k in range(12):
        a = k * PI / 6
        line(ctx, cx_ + math.sin(a) * 120, cy_ - math.cos(a) * 120, cx_ + math.sin(a) * 136, cy_ - math.cos(a) * 136,
             6, '#111')
    hours = lerp(23.0, 27.0, ease(t / 6.0))
    ha = (hours % 12) / 12 * 2 * PI
    ma = (hours % 1) * 2 * PI
    line(ctx, cx_, cy_, cx_ + math.sin(ha) * 70, cy_ - math.cos(ha) * 70, 12, '#111')
    line(ctx, cx_, cy_, cx_ + math.sin(ma) * 110, cy_ - math.cos(ma) * 110, 7, '#e01e37')
    fill_ellipse(ctx, cx_, cy_, 12, 12, '#111')
    h_disp = int(hours) % 12 or 12
    ampm = 'PM' if hours < 24 else 'AM'
    chip(ctx, f'{h_disp}:{int((hours % 1) * 60):02d} {ampm}', cx_, cy_ + 205, t, 0.1, size=36)
    # people: Jay-Z standing, L.A. Reid, Rihanna seated signing
    vgrad(ctx, 0, 1000, W, H - 1000, [(0, '#3a2c22'), (1, '#1d1612')])
    draw_person(ctx, LAREID, O_REID, 160, 1240, 560, 'r', t, 'stand', 'happy' if t > 6 else 'serious', phase=0.2)
    draw_person(ctx, JAYZ, O_JAY, 900, 1240, 590, 'l', t, 'clap' if t > 6.0 else 'stand',
                'happy' if t > 5.5 else 'neutral', gaze=(-1, 0.5))
    draw_person(ctx, RIHANNA, O_RI_2005, 540, 1480, 640, 'front', t, 'write' if t < 6.0 else 'cheer_one',
                'neutral' if t < 6.0 else 'happy', upper_only=True, gaze=(0, 1) if t < 6 else None)
    # table
    fill_rrect(ctx, 60, 1180, 960, 60, 12, '#5a3a22')
    rect(ctx, 90, 1240, 900, 220, '#432a18')
    # contract
    ctx.save()
    ctx.translate(540, 1170)
    ctx.rotate(-0.04)
    rect(ctx, -110, -40, 220, 60, '#ffffff')
    text(ctx, 'RECORDING CONTRACT', 0, -26, 16, '#111')
    sig = clamp((t - 4.5) / 1.5)
    if sig > 0:
        ctx.move_to(-60, 0)
        for k in range(int(sig * 20)):
            ctx.line_to(-60 + k * 6, -4 + math.sin(k * 1.3) * 8)
        ctx.set_line_width(3)
        col(ctx, '#1d3557')
        ctx.stroke()
    ctx.restore()
    # late-night props: pizza box, coffee
    fill_rrect(ctx, 130, 1130, 200, 40, 6, '#d8b37a')
    text(ctx, 'PIZZA', 230, 1150, 20, '#8a2b1a')
    fill_rrect(ctx, 800, 1110, 50, 60, 8, '#ffffff')
    for k in range(3):
        sy_ = 1100 - ((t * 40 + k * 20) % 60)
        line(ctx, 815 + k * 12, sy_, 815 + k * 12 + math.sin(t * 3 + k) * 5, sy_ - 18, 4, '#ffffff', 0.4)
    if t > 6.0:
        stamp(ctx, 'SIGNED 3 A.M.', 560, 560, t, 6.0, size=64, c='#ff3d8b')


# ================================================================ S4 Pon de Replay club
def scene4(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#120a24'), (1, '#060410')])
    # disco ball & beams
    bx, by = 540, 300
    for k in range(10):
        a = t * 0.8 + k * 2 * PI / 10
        ctx.move_to(bx, by)
        ctx.line_to(bx + math.cos(a - 0.04) * 1400, by + abs(math.sin(a - 0.04)) * 1400)
        ctx.line_to(bx + math.cos(a + 0.04) * 1400, by + abs(math.sin(a + 0.04)) * 1400)
        ctx.close_path()
        col(ctx, ['#ff3d8b', '#3ae0ff', '#ffd60a'][k % 3], 0.12)
        ctx.fill()
    line(ctx, bx, 220, bx, 270, 4, '#999')
    fill_ellipse(ctx, bx, by, 40, 40, '#c9d0da')
    for k in range(8):
        sparkle(ctx, bx + math.cos(t * 3 + k) * 30, by + math.sin(t * 3 + k) * 30, 8, '#ffffff')
    # screen
    fill_rrect(ctx, 220, 380, 640, 170, 14, '#000000')
    text(ctx, 'PON DE REPLAY', 540, 440, 58, '#3ae0ff', outline='#000', ow=3)
    text(ctx, 'RIHANNA • 2005', 540, 505, 30, '#ffd60a')
    # stage
    poly(ctx, [(160, 1010), (920, 1010), (1000, 1090), (80, 1090)], '#2b2b3a')
    rect(ctx, 80, 1090, 920, 50, '#1a1a24')
    for k in range(8):
        fill_ellipse(ctx, 130 + k * 118, 1115, 12, 8, ['#ff3d8b', '#3ae0ff'][(k + int(t * 6)) % 2])
    # DJ booth right
    fill_rrect(ctx, 760, 860, 200, 150, 10, '#111')
    dj = Person('#8d5524', 'locs', '#120c08', facial='goatee')
    draw_person(ctx, dj, outfit(shirt='#3ae0ff', pants='#111', shoes='#fff', hat=('cap', '#111')), 860, 1000, 360,
                'l', t, 'clap', 'happy', upper_only=True, phase=0.3)
    fill_rrect(ctx, 760, 900, 200, 110, 10, '#1d1d28')
    for k in range(2):
        fill_ellipse(ctx, 810 + k * 100, 925, 34, 12, '#333')
    # Rihanna performing (faces audience)
    draw_person(ctx, RIHANNA, O_RI_STAGE, 470, 1020, 470, 'front', t, 'mic', 'cheer', phase=0.2)
    notes(ctx, 560, 640, t, c='#ffd60a')
    # crowd dancing, facing stage
    rng = random.Random(44)
    for row in range(2):
        for i in range(7):
            P, O = crowd_person(rng)
            x = 60 + i * 160 + row * 80
            draw_person(ctx, P, O, x, 1560 + row * 260, 580, 'back', t, 'dance' if (i + row) % 2 else 'cheer',
                        'happy', phase=i * 0.7 + row)


# ================================================================ S5 studio 2010
def scene5(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#1a1d24'), (1, '#0e1014')])
    # acoustic panels
    for k in range(10):
        for j in range(2):
            fill_rrect(ctx, 50 + k * 100, 240 + j * 110, 90, 100, 8, '#2b2f38' if (k + j) % 2 else '#323844')
    # booth glass
    fill_rrect(ctx, 120, 470, 840, 470, 16, '#0f2433')
    ctx.save()
    rrect(ctx, 120, 470, 840, 470, 16)
    ctx.clip()
    vgrad(ctx, 120, 470, 840, 470, [(0, '#163a52'), (1, '#0f2433')])
    # Eminem in booth at mic
    line(ctx, 470, 960, 470, 700, 8, '#777')
    draw_person(ctx, EMINEM, O_EM_2010, 590, 1150, 620, 'l', t, 'idle_talk', 'talk', talk=True, phase=0.5)
    fill_ellipse(ctx, 470, 690, 26, 34, '#999')
    ctx.arc(445, 700, 40, 0, 2 * PI)
    ctx.set_line_width(4)
    col(ctx, '#222', 0.7)
    ctx.stroke()
    poly(ctx, [(160, 480), (260, 480), (180, 930), (120, 930)], '#ffffff', 0.06)
    ctx.restore()
    rrect(ctx, 120, 470, 840, 470, 16)
    ctx.set_line_width(14)
    col(ctx, '#2b2f38')
    ctx.stroke()
    fill_rrect(ctx, 780, 490, 160, 50, 10, '#e01e37' if int(t * 2) % 2 else '#6a0f1d')
    text(ctx, 'ON AIR', 860, 515, 28, '#ffffff')
    # control room: Rihanna listening with headphones, engineer at console
    draw_person(ctx, RIHANNA, O_RI_2010, 840, 1400, 600, 'l', t, 'stand', 'happy', phase=0.9, gaze=(-0.8, -0.3))
    hx_, hy_ = 840, 1400 - 91.5 * 6
    ctx.arc(hx_, hy_ - 10, 58, PI * 1.05, PI * 1.95)
    ctx.set_line_width(10)
    col(ctx, '#222')
    ctx.stroke()
    eng = Person('#c68a62', 'curly', '#2b1d14', female=False, facial='beard')
    draw_person(ctx, eng, outfit(shirt='#264653', pants='#111', shoes='#fff'), 270, 1420, 560, 'back', t, 'desk',
                'neutral', upper_only=True)
    # console
    poly(ctx, [(30, 1210), (1050, 1210), (1050, 1440), (30, 1440)], '#2b2f38')
    for k in range(24):
        x = 60 + k * 40
        lv = 0.5 + 0.5 * math.sin(t * 5 + k * 0.6)
        rect(ctx, x, 1240, 8, 120, '#111')
        fill_rrect(ctx, x - 8, 1240 + 100 * (1 - lv), 24, 16, 3, '#d9dde3')
    for k in range(10):
        lv = abs(math.sin(t * 7 + k))
        rect(ctx, 600 + k * 40, 1400 - lv * 40, 26, lv * 40, '#3ae0ff' if k < 7 else '#ff3d8b')
    chip(ctx, 'STUDIO • 2010', 540, 1010, t, 0.2)
    chip(ctx, 'LOVE THE WAY YOU LIE', 540, 420, t, 1.0, size=34)
    if t > 4.9:
        p = ease_out_back(clamp((t - 4.9) / 0.4))
        ctx.save()
        ctx.translate(250, 600)
        ctx.scale(p, p)
        star(ctx, 0, 0, 110, 80, 14, t, '#ffd60a')
        text(ctx, '#1', 0, -16, 64, '#111')
        text(ctx, '7 WEEKS', 0, 38, 26, '#111')
        ctx.restore()


# ================================================================ S6 The Monster 2013 billboard plaza
def scene6(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1300, [(0, '#2d1b5a'), (0.6, '#c2456a'), (1, '#ffb36b')])
    rng = random.Random(61)
    x = 0
    while x < W:
        bw = rng.uniform(80, 160)
        bh = rng.uniform(500, 950)
        rect(ctx, x, 1250 - bh, bw, bh, '#2a2440')
        for wy in range(int(1250 - bh + 14), 1240, 26):
            for wx in range(int(x + 10), int(x + bw - 12), 20):
                if rng.random() < 0.5:
                    rect(ctx, wx, wy, 10, 12, '#ffd56b', 0.7)
        x += bw + 6
    # giant digital billboard
    fill_rrect(ctx, 110, 260, 860, 560, 16, '#0b0b10')
    ctx.save()
    rrect(ctx, 130, 280, 820, 520, 10)
    ctx.clip()
    vgrad(ctx, 130, 280, 820, 520, [(0, '#0d3b66'), (1, '#4a0e3a')])
    for k in range(12):
        a = t * 0.6 + k * PI / 6
        line(ctx, 540, 560, 540 + math.cos(a) * 600, 560 + math.sin(a) * 600, 30, '#ffffff', 0.04)
    draw_person(ctx, EMINEM, O_EM_2013, 380, 1180, 640, 'r', t, 'mic', 'talk', talk=True, phase=0.2)
    draw_person(ctx, RIHANNA, O_RI_2013, 700, 1180, 620, 'l', t, 'mic', 'cheer', phase=0.7)
    text(ctx, 'THE MONSTER', 540, 330, 64, '#ffffff', outline='#000', ow=5)
    ctx.restore()
    if t > 3.4:
        p = ease_out_back(clamp((t - 3.4) / 0.4))
        ctx.save()
        ctx.translate(860, 360)
        ctx.scale(p, p)
        star(ctx, 0, 0, 90, 66, 14, t, '#ffd60a')
        text(ctx, '#1', 0, 0, 62, '#111')
        ctx.restore()
    # plaza ground
    vgrad(ctx, 0, 1250, W, H - 1250, [(0, '#4b4453'), (1, '#24212b')])
    # taxis driving
    for k, (spd, ln_) in enumerate(((320, 1270), (260, 1330))):
        span = W + 700
        off = (t * spd + k * 500) % span - 350
        draw_car(ctx, off if k == 0 else W - off, ln_, 300, '#ffd60a', facing=1 if k == 0 else -1, t=t, speed=spd,
                 lights=False)
    # pigeons
    for k in range(4):
        px_ = (t * 120 + k * 280) % (W + 200) - 100
        py_ = 900 + math.sin(t * 2 + k) * 30 - k * 40
        fl = math.sin(t * 16 + k) * 10
        poly(ctx, [(px_, py_), (px_ - 20, py_ - 6 - fl), (px_ - 4, py_ + 4)], '#d9dde3')
        poly(ctx, [(px_, py_), (px_ + 20, py_ - 6 - fl), (px_ + 4, py_ + 4)], '#d9dde3')
    # crowd looking up at billboard (backs)
    rng = random.Random(62)
    for row in range(2):
        for i in range(6):
            P, O = crowd_person(rng)
            x = 90 + i * 180 + row * 90
            act = 'phone' if (i + row) % 3 == 0 else ('point' if (i + row) % 3 == 1 else 'stand')
            draw_person(ctx, P, O, x, 1620 + row * 240, 560, 'back', t, act, 'happy', phase=i + row)
    chip(ctx, '2013', 540, 880, t, 0.2, size=36)


# ================================================================ S7 fan theory bedroom
def scene7(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1300, [(0, '#1d2747'), (1, '#2d3a63')])
    # window with moon
    fill_rrect(ctx, 760, 260, 240, 280, 10, '#0b1030')
    fill_ellipse(ctx, 880, 350, 40, 40, '#f8f3dc')
    rrect(ctx, 760, 260, 240, 280, 10)
    ctx.set_line_width(10)
    col(ctx, '#5a4a3a')
    ctx.stroke()
    # posters (generic)
    for k, (px_, c) in enumerate(((90, '#ff3d8b'), (330, '#3ae0ff'))):
        ctx.save()
        ctx.translate(px_ + 90, 360)
        ctx.rotate(-0.04 + k * 0.07)
        fill_rrect(ctx, -90, -110, 180, 230, 6, c)
        fill_ellipse(ctx, 0, -20, 50, 50, '#111', 0.7)
        text(ctx, 'MIXTAPE' if k == 0 else 'LIVE', 0, 80, 26, '#111')
        ctx.restore()
    # bed
    fill_rrect(ctx, 760, 900, 300, 200, 20, '#6b4c9a')
    fill_rrect(ctx, 780, 880, 120, 50, 20, '#ffffff')
    # desk + monitor
    vgrad(ctx, 0, 1100, W, H - 1100, [(0, '#3a2f2a'), (1, '#1c1714')])
    fill_rrect(ctx, 150, 560, 620, 400, 16, '#111')
    ctx.save()
    rrect(ctx, 170, 580, 580, 330, 8)
    ctx.clip()
    vgrad(ctx, 170, 580, 580, 330, [(0, '#2b0a3d'), (1, '#0b0b10')])
    silhouettes_post(ctx, 190, 640, 300, 200, t)
    text(ctx, 'HIDDEN MESSAGE?!', 620, 640, 30, '#ffd60a', outline='#000', ow=3)
    for k in range(3):
        y = 700 + k * 60
        poly(ctx, [(520, y), (600, y - 20), (600, y + 20)], '#e01e37')
    text(ctx, 'THEORY', 650, 860, 32, '#ff3d8b')
    rect(ctx, 170, 885, 580 * clamp(t / 5), 10, '#e01e37')
    ctx.restore()
    rect(ctx, 440, 960, 40, 60, '#111')
    # two friends at the desk, facing the screen (3/4)
    f1 = Person('#e0ac8a', 'curly', '#4a2f1c', female=False)
    f2 = Person('#6b3e26', 'braids_long', '#120c08', female=True)
    draw_person(ctx, f1, outfit(shirt='#3a5a40', pants='#111', shoes='#fff', hat=('beanie', '#ffb703')), 300, 1520,
                560, 'r', t, 'point', 'shock', upper_only=True, gaze=(0.3, -1))
    draw_person(ctx, f2, outfit(shirt='#c77dff', pants='#111', shoes='#fff'), 620, 1520, 560, 'l', t, 'phone',
                'worried', upper_only=True, phase=0.6, gaze=(-0.3, -1))
    fill_rrect(ctx, 60, 1180, 960, 60, 10, '#7a5a3a')
    rect(ctx, 80, 1240, 920, 220, '#5a412a')
    # comment bubbles floating up
    msgs = ['no way!!', 'source??', 'fake news', 'THEORY!!', 'proof?']
    for k, m in enumerate(msgs):
        tt = (t * 0.25 + k / len(msgs)) % 1.0
        x = [60, 420, 790, 110, 800][k]
        y = 1100 - tt * 800
        a = math.sin(tt * PI)
        w = text_w(ctx, m, 30) + 36
        fill_rrect(ctx, x, y, w, 56, 28, '#ffffff', 0.9 * a)
        text(ctx, m, x + w / 2, y + 28, 30, '#111', a=a)
    chip(ctx, 'FAN THEORY', 540, 250 + 0, t, 0.2, size=34)


# ================================================================ S8 fact check library
def scene8(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1300, [(0, '#3b2a1e'), (1, '#4c3626')])
    # tall shelves
    rng = random.Random(81)
    for sx in (40, 560):
        fill_rrect(ctx, sx, 230, 480, 820, 6, '#2a1a10')
        for row in range(6):
            y = 250 + row * 130
            rect(ctx, sx + 10, y + 112, 460, 12, '#5a3a22')
            bx = sx + 18
            while bx < sx + 460:
                bw = rng.uniform(18, 34)
                bh = rng.uniform(70, 108)
                rect(ctx, bx, y + 112 - bh, bw, bh, rng.choice(['#8a1c2b', '#1d3557', '#2a9d8f', '#e9c46a', '#6d597a', '#d9d9d9']))
                bx += bw + 3
    # lamp glow
    radial_glow(ctx, 540, 980, 520, '#ffe2a6', 0.25)
    # archive screen
    fill_rrect(ctx, 610, 760, 360, 230, 12, '#111')
    rect(ctx, 625, 775, 330, 200, '#0d1b2a')
    text(ctx, 'INTERVIEW ARCHIVE', 790, 805, 22, '#3ae0ff')
    q = 'eminem saved rihanna'
    n = int(clamp((t - 0.3) / 1.5) * len(q))
    fill_rrect(ctx, 640, 830, 300, 40, 6, '#ffffff')
    text(ctx, q[:n] + ('|' if int(t * 3) % 2 else ''), 650, 850, 20, '#111', align='left')
    if t > 2.0:
        text(ctx, '0 RESULTS', 790, 920, 44, '#ff3d8b')
    # researcher with magnifier & stacks
    res = Person('#8d5524', 'bun', '#1a120c', female=True, glasses=True)
    draw_person(ctx, res, outfit(shirt='#f1faee', jacket='#2a9d8f', pants='#264653', shoes='#111'), 330, 1480, 640,
                'r', t, 'point', 'serious' if t < 4 else 'happy', upper_only=True, gaze=(1, 0))
    fill_rrect(ctx, 40, 1180, 1000, 60, 10, '#6b4226')
    rect(ctx, 70, 1240, 940, 220, '#4a2e1a')
    for k in range(4):
        ctx.save()
        ctx.translate(780 + k * 18, 1150 - k * 22)
        ctx.rotate(0.05 * (k % 2 - 0.5))
        rect(ctx, -110, -10, 220, 22, ['#f5f1e6', '#e9e2d0', '#f5f1e6', '#ddd5c0'][k])
        ctx.restore()
    # magnifier sweeping
    mx = 540 + math.sin(t * 1.5) * 120
    ctx.arc(mx, 1100, 60, 0, 2 * PI)
    ctx.set_line_width(12)
    col(ctx, '#8a5a2b')
    ctx.stroke()
    fill_ellipse(ctx, mx, 1100, 54, 54, '#bde0fe', 0.35)
    line(ctx, mx + 44, 1144, mx + 110, 1210, 18, '#5a3a22')
    stamp(ctx, 'FAN THEORY', 540, 520, t, 4.1, size=84, c='#e01e37')
    stamp(ctx, 'NOT HISTORY', 540, 650, t, 5.2, size=70, c='#ff3d8b', rot=0.06)


# ================================================================ S9 outro graffiti alley (no humans)
def scene9(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#0b0b14'), (1, '#1a1024')])
    # brick wall
    for row in range(40):
        y = 220 + row * 34
        off = 40 if row % 2 else 0
        for k in range(-1, 14):
            rect(ctx, k * 84 + off, y, 80, 30, '#3a1f2a' if (k + row) % 3 else '#45242f')
    # neon sign flicker
    on = 0.6 + 0.4 * (1 if int(t * 7) % 9 else 0)
    radial_glow(ctx, 540, 300, 300, '#ff3d8b', 0.25 * on)
    # graffiti tag being sprayed in
    lines_ = [('Stay tuned to', '#ffffff', 60), ('gangstashorts', '#ff3d8b', 100),
              ('for more Hip Hop', '#3ae0ff', 60), ("legends' stories!", '#ffd60a', 66)]
    for k, (s, c, sz) in enumerate(lines_):
        p = clamp((t - 0.1 - k * 0.25) / 0.5)
        if p <= 0:
            continue
        ctx.save()
        ctx.translate(540, 360 + k * 115)
        ctx.rotate(-0.04 + k * 0.02)
        wv = text_w(ctx, s, sz)
        ctx.rectangle(-wv / 2 - 10, -sz, (wv + 20) * p, sz * 2)
        ctx.clip()
        text(ctx, s, 0, 0, sz, c, outline='#000000', ow=9, shadow=True)
        ctx.restore()
    # drips
    for k in range(6):
        x = 260 + k * 110
        L = clamp((t - 0.6 - k * 0.1) / 2) * 80
        line(ctx, x, 470, x, 470 + L, 5, '#ff3d8b', 0.8)
    # boombox with pumping speakers
    bx, by = 540, 1130
    fill_rrect(ctx, bx - 300, by - 160, 600, 320, 30, '#1d1d24')
    line(ctx, bx - 220, by - 160, bx - 160, by - 240, 12, '#999')
    line(ctx, bx + 220, by - 160, bx + 160, by - 240, 12, '#999')
    line(ctx, bx - 160, by - 240, bx + 160, by - 240, 12, '#999')
    pump = 1 + 0.08 * abs(math.sin(t * 9))
    for sx in (bx - 170, bx + 170):
        fill_ellipse(ctx, sx, by + 20, 105 * pump, 105 * pump, '#2f2f3a')
        fill_ellipse(ctx, sx, by + 20, 70 * pump, 70 * pump, '#111')
        fill_ellipse(ctx, sx, by + 20, 22, 22, '#ff3d8b')
    fill_rrect(ctx, bx - 70, by - 120, 140, 60, 8, '#3ae0ff')
    for k in range(5):
        hgt = 10 + 30 * abs(math.sin(t * 8 + k))
        rect(ctx, bx - 55 + k * 24, by - 66 - hgt, 14, hgt, '#0b0b14')
    # spray cans
    for k, (x, c) in enumerate(((140, '#ff3d8b'), (220, '#3ae0ff'), (900, '#ffd60a'))):
        fill_rrect(ctx, x - 26, 1240, 52, 120, 12, c)
        rect(ctx, x - 12, 1222, 24, 20, '#ddd')
    # sneakers on a wire
    line(ctx, 0, 250, W, 290, 3, '#111')
    sw = math.sin(t * 2) * 0.2
    for k in (-1, 1):
        ctx.save()
        ctx.translate(950 + k * 30, 266)
        ctx.rotate(sw * k)
        line(ctx, 0, 0, 0, 60, 2, '#111')
        fill_rrect(ctx, -30, 60, 60, 26, 10, '#ffffff')
        rect(ctx, -30, 80, 60, 6, '#ff3d8b')
        ctx.restore()
    # sound waves
    for k in range(3):
        r = ((t * 200 + k * 120) % 360) + 120
        ctx.arc(bx, by, r, PI * 1.15, PI * 1.85)
        ctx.set_line_width(5)
        col(ctx, '#3ae0ff', max(0, 1 - r / 480))
        ctx.stroke()
    for i in range(18):
        rr = random.Random(i)
        sparkle(ctx, rr.uniform(80, 1000), rr.uniform(240, 1800), 8 + 8 * abs(math.sin(t * 3 + i)), '#fff3b0', 0.9)


SLIDES = [
    dict(name='01_hook', title='DID YOU KNOW?', start=0.0, end=9.2, fn=scene1, trivia=True),
    dict(name='02_the_audition', title='THE AUDITION', start=9.2, end=17.75, fn=scene2),
    dict(name='03_three_am_deal', title='THE 3 A.M. DEAL', start=17.75, end=24.8, fn=scene3),
    dict(name='04_pon_de_replay', title='PON DE REPLAY', start=24.8, end=28.3, fn=scene4),
    dict(name='05_studio_2010', title='LOVE THE WAY YOU LIE', start=28.3, end=35.2, fn=scene5),
    dict(name='06_the_monster', title='THE MONSTER', start=35.2, end=39.75, fn=scene6),
    dict(name='07_fan_theory', title='THE FAN THEORY', start=39.75, end=45.0, fn=scene7),
    dict(name='08_fact_check', title='FACT CHECK', start=45.0, end=51.3, fn=scene8),
    dict(name='09_stay_tuned', title='STAY TUNED', start=51.3, end=56.0, fn=scene9),
]

# flush border: the picture is shrunk to sit inside a border that runs from the frame edge
LOOP_BORDER = 'flush'
FIT_SCALE = 0.76
TITLE_Y = 300
BADGE_POS = (858, 300)
