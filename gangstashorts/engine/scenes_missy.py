"""Scenes for: Missy Elliott, from "The Rain" (1997) to Venus (2024)."""
import random
from engine import *

PREFIX = 'gangstashorts_missy'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (850, 640)
THEME.update(gold='#d9b8ff', red='#00c2ff', black='#0b0814')


def O_(**kw):
    ex = {k: kw.pop(k) for k in ('tex', 'heels', 'hood', 'hood_up', 'acc', 'fit') if k in kw}
    o = outfit(**kw)
    o.update({'tex': {}, 'acc': (), 'fit': 'regular'})
    o.update(ex)
    return o


# cast (approximate looks, no real likeness)
MISSY = Person('#5a3424', 'waves', '#0d0907', female=True, lashes=True, earrings='hoop_gold', build=1.25, eye='#2e1a0f')
HYPE = Person('#4f2c1d', 'buzz', '#0d0907', facial='goatee', build=1.05)
LATIFAH = Person('#6b3e26', 'long_sidepart', '#1a120c', female=True, lashes=True, earrings='hoop_gold', build=1.25)

O_MISSY_97 = O_(shirt='#111111', pants='#111111', shoes='#111111', chain='silver', pendant='MISSY', acc=('shades',), fit='baggy')
O_MISSY_TV = O_(shirt='#ffffff', jacket='#c1121f', pants='#111', shoes='#fff', chain='gold', pendant='MISSY', fit='baggy',
                tex={'jacket': 'track', 'pants': 'track'}, acc=('shades',))
O_MISSY_23 = O_(shirt='#111111', jacket='#b5179e', pants='#111', shoes='#d9b8ff', chain='gold', pendant='MISSY',
                tex={'jacket': 'satin', 'shirt': 'satin'})
O_HYPE = O_(shirt='#2b2d42', pants='#1d1d1d', shoes='#fff', tag='HYPE WILLIAMS', hat=('cap_back', '#111'), fit='baggy')
O_LATIFAH = O_(shirt='#d4af37', pants='#d4af37', shoes='#d4af37', dress='#d4af37', tag='QUEEN LATIFAH', heels=True,
               tex={'dress': 'satin', 'shirt': 'satin'})


def chip(ctx, s, x, y, t, appear=0.0, bg=None, fg=None, size=30):
    p = ease_out_back(clamp((t - appear) / 0.4))
    if p <= 0:
        return
    bg = bg or THEME['black']
    fg = fg or THEME['gold']
    w = text_w(ctx, s, size) + 44
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(p, p)
    fill_rrect(ctx, -w / 2, -30, w, 60, 30, bg)
    rrect(ctx, -w / 2, -30, w, 60, 30)
    ctx.set_line_width(3)
    col(ctx, THEME['red'])
    ctx.stroke()
    text(ctx, s, 0, 0, size, fg)
    ctx.restore()


def panel(ctx, lines, cx, cy, t, appear=0.2, w=740):
    p = ease_out_back(clamp((t - appear) / 0.5))
    if p <= 0:
        return
    h = 70 + 62 * len(lines)
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(p, p)
    fill_rrect(ctx, -w / 2, -h / 2, w, h, 30, THEME['black'], 0.9)
    rrect(ctx, -w / 2, -h / 2, w, h, 30)
    ctx.set_line_width(5)
    col(ctx, THEME['red'])
    ctx.stroke()
    for i, (s, c, sz) in enumerate(lines):
        text(ctx, s, 0, -h / 2 + 66 + i * 62, sz, c, outline='#000', ow=4)
    ctx.restore()


def venus(ctx, x, y, r, t):
    radial_glow(ctx, x, y, r * 2.2, '#ffd28a', 0.35)
    g = cairo.RadialGradient(x - r * 0.3, y - r * 0.3, r * 0.1, x, y, r)
    g.add_color_stop_rgb(0, *hx('#fff1c9'))
    g.add_color_stop_rgb(0.6, *hx('#f2b866'))
    g.add_color_stop_rgb(1, *hx('#b8742a'))
    ctx.arc(x, y, r, 0, 2 * PI)
    ctx.set_source(g)
    ctx.fill()
    for k in range(4):
        ctx.save()
        ctx.arc(x, y, r, 0, 2 * PI)
        ctx.clip()
        yy = y - r * 0.6 + k * r * 0.4 + math.sin(t + k) * 4
        line(ctx, x - r, yy, x + r, yy + r * 0.1, r * 0.08, '#fff6dc', 0.35)
        ctx.restore()


def beam(ctx, x0, y0, x1, y1, t, c='#00c2ff'):
    line(ctx, x0, y0, x1, y1, 6, c, 0.35)
    for k in range(6):
        f = ((t * 0.6) + k / 6) % 1.0
        px, py = lerp(x0, x1, f), lerp(y0, y1, f)
        radial_glow(ctx, px, py, 26, c, 0.8)
        fill_ellipse(ctx, px, py, 7, 7, '#ffffff')
        # tiny music note riding the beam
        fill_ellipse(ctx, px + 16, py - 10, 6, 5, '#ffffff', 0.9)
        line(ctx, px + 22, py - 10, px + 22, py - 32, 3, '#ffffff', 0.9)


def stars(ctx, t, seed, n, x0, y0, x1, y1):
    rng = random.Random(seed)
    for i in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        r = rng.uniform(1.2, 3.2)
        fill_ellipse(ctx, x, y, r, r, '#ffffff', 0.35 + 0.6 * abs(math.sin(t * rng.uniform(1, 3) + i)))


def puffy_suit(ctx, x, y, h, t):
    """The famous inflatable black suit drawn over a standing figure (glossy black puffs)."""
    u = h / 100
    puffs = [(0, -63, 23, 20), (0, -50, 22, 12), (-15, -76, 11, 9), (15, -76, 11, 9),
             (-24, -66, 9, 12), (24, -66, 9, 12), (-27, -52, 8, 11), (27, -52, 8, 11),
             (-8, -36, 10, 12), (8, -36, 10, 12), (-9, -20, 9, 11), (9, -20, 9, 11), (-9, -7, 8, 7), (9, -7, 8, 7)]
    wob = math.sin(t * 6) * 0.6 * u
    for (px, py, rx, ry) in puffs:
        fill_ellipse(ctx, x + px * u, y + py * u + wob, rx * u + 1.2 * u, ry * u + 1.2 * u, '#1a1216')
        fill_ellipse(ctx, x + px * u, y + py * u + wob, rx * u, ry * u, '#0d0d10')
        fill_ellipse(ctx, x + px * u - rx * u * 0.35, y + py * u - ry * u * 0.4 + wob, rx * u * 0.35, ry * u * 0.18, '#ffffff', 0.35)


# ================================================================ S1 planetarium (hook)
def scene1(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#050318'), (1, '#120a2a')])
    # dome
    ctx.save()
    ctx.arc(540, 1250, 900, PI, 2 * PI)
    ctx.clip()
    vgrad(ctx, 0, 300, W, 1000, [(0, '#0a0730'), (1, '#1f1450')])
    stars(ctx, t, 1, 110, 0, 340, W, 1200)
    # Earth on the left, Venus on the right, beam between
    fill_ellipse(ctx, 260, 980, 70, 70, '#2a6fdb')
    fill_ellipse(ctx, 240, 965, 30, 20, '#3a9d5d')
    venus(ctx, 820, 760, 95, t)
    beam(ctx, 320, 950, 740, 790, t)
    ctx.restore()
    ctx.arc(540, 1250, 900, PI, 2 * PI)
    ctx.set_line_width(6)
    col(ctx, '#3a2d6a')
    ctx.stroke()
    text(ctx, '158 MILLION MILES', 540, 870, 34, '#ffffff', outline='#000', ow=4, a=clamp((t - 2.6) / 0.5))
    # projector + audience looking up
    rect(ctx, 0, 1250, W, H - 1250, '#151026')
    fill_rrect(ctx, 480, 1180, 120, 80, 20, '#444')
    fill_ellipse(ctx, 540, 1180, 40, 40, '#777')
    rng = random.Random(7)
    for row in range(2):
        for i in range(5):
            P, O = crowd_person(rng)
            x = 200 + i * 170 + row * 85
            draw_person(ctx, P, O, x, 1680 + row * 180, 540, 'back', t, 'point' if (i + row) % 3 == 0 else 'stand', 'happy',
                        phase=i + row, upper_only=True)
    panel(ctx, [('A HIP HOP SONG', '#ffffff', 46), ('SENT ALL THE WAY', THEME['gold'], 46), ('TO VENUS', '#ffd28a', 54)],
          540, 520, t)


# ================================================================ S2 1997: TV-store window
def scene2(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#1d1a2a'), (1, '#0e0c16')])
    fill_rrect(ctx, 180, 380, 720, 760, 14, '#2b2838')
    text(ctx, 'ELECTRONICS', 540, 420, 34, '#ffd28a')
    # wall of TVs showing the same video
    for r in range(3):
        for c in range(3):
            x, y = 210 + c * 225, 470 + r * 215
            fill_rrect(ctx, x, y, 210, 195, 14, '#151515')
            ctx.save()
            rrect(ctx, x + 12, y + 12, 186, 150, 10)
            ctx.clip()
            vgrad(ctx, x + 12, y + 12, 186, 150, [(0, '#3a1d6a'), (1, '#0b0814')])
            draw_person(ctx, MISSY, O_MISSY_TV, x + 105, y + 230, 210, 'front', t, 'dance', 'cheer', phase=r + c,
                        upper_only=True)
            for k in range(6):
                line(ctx, x + 12, y + 12 + ((t * 120 + k * 30) % 150), x + 198, y + 12 + ((t * 120 + k * 30) % 150), 1,
                     '#ffffff', 0.08)
            ctx.restore()
            fill_ellipse(ctx, x + 190, y + 178, 5, 5, '#3ae0ff' if int(t * 3 + r + c) % 2 else '#155')
    # album card
    fill_rrect(ctx, 360, 1150, 360, 90, 12, '#d9b8ff')
    text(ctx, 'SUPA DUPA FLY • 1997', 540, 1195, 30, '#111')
    # sidewalk + passers-by stopping to watch
    rect(ctx, 0, 1250, W, H - 1250, '#2a2a33')
    rng = random.Random(22)
    for k, (x, fc, act) in enumerate(((260, 'back', 'point'), (420, 'back', 'stand'), (660, 'back', 'cheer_one'), (820, 'back', 'stand'))):
        P, O = crowd_person(rng)
        O['fit'] = 'baggy'
        draw_person(ctx, P, O, x, 1815, 500, fc, t, act, 'happy', phase=k)


# ================================================================ S3 "The Rain" fisheye rain set
def scene3(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#0a0b12'), (1, '#18151f')])
    # fisheye lens view
    cx_, cy_, R_ = 540, 860, 360
    ctx.save()
    ctx.arc(cx_, cy_, R_, 0, 2 * PI)
    ctx.clip()
    vgrad(ctx, cx_ - R_, cy_ - R_, 2 * R_, 2 * R_, [(0, '#2a2f4a'), (1, '#0f1222')])
    rng = random.Random(3)
    for i in range(140):
        x = rng.uniform(cx_ - R_, cx_ + R_)
        y = (rng.uniform(0, 2 * R_) + t * 900) % (2 * R_) + cy_ - R_
        line(ctx, x, y, x - 4, y + 26, 2, '#bcd4ff', 0.6)
    bob = abs(math.sin(t * 4)) * 10
    draw_person(ctx, MISSY, O_MISSY_97, cx_, cy_ + 330 - bob, 520, 'front', t, 'stand', 'cheer')
    puffy_suit(ctx, cx_, cy_ + 330 - bob, 520, t)
    ctx.restore()
    ctx.arc(cx_, cy_, R_, 0, 2 * PI)
    ctx.set_line_width(22)
    col(ctx, '#2b2b2b')
    ctx.stroke()
    ctx.arc(cx_, cy_, R_ + 14, 0, 2 * PI)
    ctx.set_line_width(4)
    col(ctx, THEME['red'], 0.7)
    ctx.stroke()
    chip(ctx, '"THE RAIN" • 1997', 540, 440, t, 0.3, size=32)
    # director at the monitor, front left
    rect(ctx, 0, 1280, W, H - 1280, '#1a1720')
    fill_rrect(ctx, 520, 1240, 240, 170, 10, '#222')
    rect(ctx, 535, 1255, 210, 120, '#2a2f4a')
    fill_ellipse(ctx, 640, 1315, 22, 30, '#0d0d10')
    draw_person(ctx, HYPE, O_HYPE, 330, 1620, 560, 'r', t, 'point', 'happy', phase=0.4, gaze=(1, 0))
    if t > 5.6:
        chip(ctx, 'THE PUFFED-UP SUIT', 540, 1190, t, 5.6, size=28)


# ================================================================ S4 barbershop: Rolling Stone ranking
def scene4(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1250, [(0, '#e8e0d0'), (1, '#cfc4ae')])
    # mirror + barber pole
    fill_rrect(ctx, 200, 420, 680, 380, 12, '#a9c6d8')
    fill_rrect(ctx, 200, 420, 680, 380, 12, '#ffffff', 0.2)
    rrect(ctx, 200, 420, 680, 380, 12)
    ctx.set_line_width(10)
    col(ctx, '#8a6a3a')
    ctx.stroke()
    ctx.save()
    fill_rrect(ctx, 820, 840, 50, 260, 25, '#ffffff')
    rrect(ctx, 820, 840, 50, 260, 25)
    ctx.clip()
    for k in range(10):
        yy = 820 + ((k * 50 + t * 80) % 320)
        poly(ctx, [(820, yy), (870, yy - 40), (870, yy - 20), (820, yy + 20)], '#c1121f')
    ctx.restore()
    # checkered floor
    for r in range(8):
        for c in range(10):
            rect(ctx, c * 108, 1250 + r * 90, 108, 90, '#111' if (r + c) % 2 else '#eee')
    # chair + customer reading the magazine, barber cutting
    fill_rrect(ctx, 330, 1120, 300, 60, 10, '#7a1f1f')
    rect(ctx, 460, 1180, 40, 160, '#999')
    cust = Person('#8d5524', 'fade', '#120c08', facial='goatee')
    draw_person(ctx, cust, O_(shirt='#ffffff', pants='#2b2d42', shoes='#fff'), 480, 1480, 560, 'front', t, 'phone', 'shock',
                upper_only=True, gaze=(0, 1))
    # magazine in hands
    fill_rrect(ctx, 380, 1050, 200, 150, 6, '#d62828')
    text(ctx, 'ROLLING STONE', 480, 1080, 18, '#ffffff')
    text(ctx, '#1 RAP VIDEO', 480, 1125, 26, '#ffd60a')
    text(ctx, '"THE RAIN"', 480, 1165, 22, '#ffffff')
    barber = Person('#5a3424', 'short', '#0d0907', facial='beard', build=1.2)
    draw_person(ctx, barber, O_(shirt='#ffffff', pants='#111', shoes='#111', tag='BARBER'), 760, 1400, 600, 'l', t, 'idle_talk',
                'happy', talk=True, phase=0.6)
    if t > 1.7:
        p = ease_out_back(clamp((t - 1.7) / 0.4))
        ctx.save()
        ctx.translate(540, 600)
        ctx.scale(p, p)
        star(ctx, 0, 0, 130, 95, 14, t, '#ffd60a')
        text(ctx, '#1', 0, -18, 80, '#111')
        text(ctx, 'OF ALL TIME', 0, 48, 26, '#111')
        ctx.restore()


# ================================================================ S5 2023 Hall of Fame stage
def scene5(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#0b0814'), (1, '#1d0f2a')])
    # arena lights + screen
    for k in range(7):
        a = -PI / 2 + (k - 3) * 0.22 + 0.06 * math.sin(t + k)
        g = cairo.LinearGradient(540, 260, 540 + math.cos(a) * 900, 260 + math.sin(a) * -900)
        ctx.move_to(540, 1100)
        ctx.line_to(540 + math.cos(a - 0.04) * 1000, 1100 + math.sin(a - 0.04) * 1000)
        ctx.line_to(540 + math.cos(a + 0.04) * 1000, 1100 + math.sin(a + 0.04) * 1000)
        ctx.close_path()
        col(ctx, '#d9b8ff' if k % 2 else '#00c2ff', 0.1)
        ctx.fill()
    fill_rrect(ctx, 230, 380, 620, 260, 12, '#111')
    text(ctx, 'ROCK & ROLL', 540, 450, 48, '#d9b8ff')
    text(ctx, 'HALL OF FAME', 540, 510, 48, '#ffffff')
    text(ctx, 'CLASS OF 2023', 540, 580, 28, '#00c2ff')
    # stage
    poly(ctx, [(170, 1110), (910, 1110), (960, 1180), (120, 1180)], '#2b2440')
    rect(ctx, 120, 1180, 840, 50, '#1a1530')
    # Queen Latifah presenting, Missy accepting (facing audience, slight turn)
    draw_person(ctx, LATIFAH, O_LATIFAH, 360, 1120, 440, 'r', t, 'point', 'happy', phase=0.3)
    draw_person(ctx, MISSY, O_MISSY_23, 650, 1120, 450, 'front', t, 'cheer_one', 'cheer', phase=0.7)
    # trophy in Missy's raised hand area
    tx, ty = 690, 1120 - 450 * 1.02
    fill_rrect(ctx, tx - 14, ty, 28, 50, 6, '#d4af37')
    fill_ellipse(ctx, tx, ty, 26, 20, '#ffd28a')
    sparkle(ctx, tx + 20, ty - 10, 16 + 6 * math.sin(t * 6), '#ffffff')
    # crowd (backs) cheering
    rng = random.Random(55)
    for row in range(2):
        for i in range(6):
            P, O = crowd_person(rng)
            x = 200 + i * 140 + row * 70
            draw_person(ctx, P, O, x, 1720 + row * 160, 520, 'back', t, 'cheer' if (i + row) % 2 else 'clap', 'happy', phase=i + row,
                        upper_only=True)
    chip(ctx, 'FIRST FEMALE RAPPER INDUCTED', 540, 1205, t, 5.0, bg='#b5179e', fg='#ffffff', size=26)


# ================================================================ S6 NASA dish in the desert, July 12, 2024
def scene6(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1300, [(0, '#1b1446'), (0.65, '#d4709a'), (1, '#ffb36b')])
    stars(ctx, t, 6, 40, 160, 250, 920, 700)
    venus(ctx, 780, 470, 34, t)
    # mountains + desert
    poly(ctx, [(0, 1100), (180, 930), (360, 1060), (560, 900), (760, 1050), (960, 920), (1080, 1000), (1080, 1300), (0, 1300)], '#5a3a4a')
    rect(ctx, 0, 1250, W, H - 1250, '#c98a55')
    # giant dish
    dx, dy = 470, 990
    line(ctx, dx, dy + 40, dx, 1260, 26, '#cfd3da')
    poly(ctx, [(dx - 90, 1260), (dx + 90, 1260), (dx + 40, dy + 60), (dx - 40, dy + 60)], '#a9aeb8')
    ctx.save()
    ctx.translate(dx, dy)
    ctx.rotate(-0.55)
    ctx.scale(1, 0.55)
    ctx.arc(0, 0, 210, 0, 2 * PI)
    col(ctx, '#e9ecf1')
    ctx.fill_preserve()
    ctx.set_line_width(6)
    col(ctx, '#8a8f99')
    ctx.stroke()
    for k in range(1, 4):
        ctx.arc(0, 0, 210 * k / 4, 0, 2 * PI)
        ctx.set_line_width(2)
        col(ctx, '#b9bec8')
        ctx.stroke()
    ctx.restore()
    line(ctx, dx, dy, dx + 90, dy - 120, 6, '#8a8f99')
    if t > 3.0:
        beam(ctx, dx + 90, dy - 120, 760, 490, t)
    # engineers watching, hard hats
    for k, (x, fc) in enumerate(((300, 'r'), (770, 'l'))):
        eng = Person(['#e0ac8a', '#6b3e26'][k], 'short', ['#4a2f1c', '#0d0907'][k], female=(k == 1), facial=None)
        draw_person(ctx, eng, O_(shirt='#2a6fdb', pants='#2b2d42', shoes='#5a3a22', hat=('cap', '#ffd60a'), tag='NASA'),
                    x, 1560, 560, fc, t, 'cheer' if t > 3.0 else 'stand', 'happy' if t > 3.0 else 'neutral', phase=k)
    chip(ctx, 'JULY 12, 2024 • CALIFORNIA', 540, 440, t, 0.3, size=28)


# ================================================================ S7 mission control: reaches Venus in ~14 min
def scene7(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#0b1020'), (1, '#141a30')])
    # big wall screen
    fill_rrect(ctx, 190, 380, 700, 470, 12, '#05070f')
    stars(ctx, t, 9, 60, 200, 390, 880, 840)
    fill_ellipse(ctx, 270, 760, 40, 40, '#2a6fdb')
    venus(ctx, 800, 470, 50, t)
    prog = clamp(t / 5.5)
    beam(ctx, 300, 740, lerp(300, 760, prog), lerp(740, 490, prog), t)
    mins = int(prog * 14)
    text(ctx, f'{mins:02d}:{int((prog * 14 % 1) * 60):02d}', 540, 800, 56, '#00c2ff')
    if prog >= 1:
        chip(ctx, 'ARRIVED AT VENUS', 540, 600, t, 5.5, bg='#00c2ff', fg='#0b0814', size=30)
    # desks + engineers cheering
    rect(ctx, 0, 1150, W, H - 1150, '#10141f')
    for row in range(2):
        fill_rrect(ctx, 160, 1120 + row * 220, 760, 50, 8, '#2b3245')
        for k in range(5):
            fill_rrect(ctx, 190 + k * 150, 1060 + row * 220, 110, 70, 6, '#0d2a40')
            line(ctx, 200 + k * 150, 1100 + row * 220, 290 + k * 150, 1090 + row * 220 + math.sin(t * 4 + k) * 8, 3, '#3ae0ff')
    rng = random.Random(70)
    for k, x in enumerate((260, 440, 640, 820)):
        P, O = crowd_person(rng)
        O.update(hat=None, hood_up=False, jacket=None, shirt=rng.choice(['#e9e9e9', '#2a6fdb', '#3a5a40']), tag='NASA')
        cheering = t > 5.5
        draw_person(ctx, P, O, x, 1640, 520, 'front' if k % 2 else ('r' if k == 0 else 'l'), t, 'cheer' if cheering else 'desk',
                    'cheer' if cheering else 'neutral', phase=k, upper_only=True)
    chip(ctx, 'FIRST HIP HOP SONG IN DEEP SPACE', 540, 940, t, 0.3, size=26)


# ================================================================ S8 outro: Venus (no humans)
def scene8(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#05030f'), (1, '#1a0b2a')])
    stars(ctx, t, 8, 140, 160, 90, 920, 1830)
    venus(ctx, 540, 1080, 220, t)
    # orbit ring with the channel name
    ctx.save()
    ctx.translate(540, 1080)
    ctx.scale(1, 0.32)
    ctx.arc(0, 0, 340, 0, 2 * PI)
    ctx.set_line_width(6)
    col(ctx, '#00c2ff', 0.6)
    ctx.stroke()
    ctx.restore()
    a = t * 1.2
    ox, oy = 540 + math.cos(a) * 340, 1080 + math.sin(a) * 340 * 0.32
    radial_glow(ctx, ox, oy, 40, '#00c2ff', 0.9)
    fill_ellipse(ctx, ox, oy, 10, 10, '#ffffff')
    lines = [('Stay tuned to', '#ffffff', 58), ('gangstashorts', THEME['gold'], 92),
             ('for more Hip Hop', '#ffffff', 58), ("legends' stories!", '#00c2ff', 62)]
    for k, (s, c, sz) in enumerate(lines):
        p = ease_out_back(clamp((t - 0.1 - k * 0.15) / 0.45))
        ctx.save()
        ctx.translate(540, 420 + k * 95)
        ctx.scale(p, p)
        text(ctx, s, 0, 0, sz, c, outline='#000000', ow=7, shadow=True)
        ctx.restore()


SLIDES = [
    dict(name='01_hook', title='PICTURE THIS', start=0.0, end=9.8, fn=scene1, trivia=True),
    dict(name='02_supa_dupa_fly', title='1997', start=9.8, end=15.5, fn=scene2),
    dict(name='03_the_rain', title='"THE RAIN"', start=15.5, end=24.7, fn=scene3),
    dict(name='04_number_one', title='NUMBER ONE', start=24.7, end=29.1, fn=scene4),
    dict(name='05_hall_of_fame', title='HALL OF FAME', start=29.1, end=37.5, fn=scene5),
    dict(name='06_the_dish', title='NASA', start=37.5, end=46.5, fn=scene6),
    dict(name='07_venus', title='14 MINUTES', start=46.5, end=53.8, fn=scene7),
    dict(name='08_stay_tuned', title='STAY TUNED', start=53.8, end=58.6, fn=scene8),
]
