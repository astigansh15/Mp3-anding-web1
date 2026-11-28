"""Scenes for: how Tupac made "Hit 'Em Up" (1996)."""
import random
from engine import *

PREFIX = 'gangstashorts_hitemup'
LOOP_BORDER = 'flush'
BADGE_POS = (840, 660)
TITLE_Y = 300
THEME.update(gold='#f2c14e', red='#d62828', black='#0b0b0b')


def O_(**kw):
    ex = {k: kw.pop(k) for k in ('tex', 'heels', 'hood', 'hood_up', 'acc', 'fit') if k in kw}
    o = outfit(**kw)
    o.update({'tex': {}, 'acc': (), 'fit': 'baggy'})
    o.update(ex)
    return o


# cast (approximate looks, no real likeness)
TUPAC = Person('#8a5a3b', 'bald', facial='goatee', lashes=True, earrings='hoop_gold', brow=1.25, eye='#2e1a0f')
BIGGIE = Person('#3b2219', 'buzz', '#0d0907', facial='mustache', build=1.95)
SUGE = Person('#4a2a1c', 'bald', facial='goatee', build=1.55)
JOHNNYJ = Person('#c68a62', 'short', '#1a120c', facial='goatee', build=1.0)
FATAL = Person('#4f2c1d', 'buzz', '#0d0907', facial='goatee', build=1.1)
KADAFI = Person('#6b3e26', 'cornrows', '#0d0907', facial=None, build=1.0)
EDI = Person('#5a3424', 'fade', '#0d0907', facial='stubble', build=1.05)

O_TUPAC = O_(shirt='#f5f5f5', pants='#2f4a72', shoes='#ffffff', sole='#d62828', chain='gold', pendant='TUPAC',
             hat=('bandana_front', '#111111'), tex={'pants': 'denim'})
O_TUPAC_PRISON = O_(shirt='#3a5a40', pants='#3a5a40', shoes='#f5f5f5', tag='TUPAC', sleeves='short')
O_TUPAC_LEAVE = O_(shirt='#f5f5f5', jacket='#111111', pants='#1d1d1d', shoes='#111', chain='gold', pendant='TUPAC',
                   tex={'jacket': 'leather'})
O_BIGGIE = O_(shirt='#c1121f', pants='#1d1d1d', shoes='#111', tag='BIGGIE', sleeves='long', hat=('kangol', '#1d1d1d'),
              tex={'shirt': 'coogi'})
O_SUGE = O_(shirt='#d62828', pants='#d62828', shoes='#111', tag='SUGE', sleeves='long', acc=('shades',),
            tex={'pants': 'track', 'shirt': 'track'})
O_JJ = O_(shirt='#264653', pants='#1d1d1d', shoes='#ffffff', tag='JOHNNY "J"', hat=('cap_back', '#111'))
O_FATAL = O_(shirt='#111111', pants='#2f4a72', shoes='#fff', chain='gold', pendant='HUSSEIN FATAL', tex={'pants': 'denim'})
O_KADAFI = O_(shirt='#e9e9e9', pants='#1d1d1d', shoes='#d62828', chain='gold', pendant='KADAFI', hat=('cap_tilt', '#d62828'))
O_EDI = O_(shirt='#3d405b', pants='#2f4a72', shoes='#fff', chain='gold', pendant='E.D.I. MEAN', hat=('beanie', '#111'),
           tex={'pants': 'denim'})


def chip(ctx, s, x, y, t, appear=0.0, bg=None, fg=None, size=32):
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
    col(ctx, THEME['gold'])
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
    col(ctx, THEME['gold'])
    ctx.stroke()
    for i, (s, c, sz) in enumerate(lines):
        text(ctx, s, 0, -h / 2 + 66 + i * 62, sz, c, outline='#000', ow=4)
    ctx.restore()


def vinyl(ctx, x, y, r, t, label='#d62828', spin=1.0, text1='', text2=''):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(t * spin)
    fill_ellipse(ctx, 0, 0, r, r, '#111')
    for rr in range(int(r * 0.4), int(r), 8):
        ctx.arc(0, 0, rr, 0, 2 * PI)
        ctx.set_line_width(1.5)
        col(ctx, '#2a2a2a')
        ctx.stroke()
    fill_ellipse(ctx, 0, 0, r * 0.36, r * 0.36, label)
    if text1:
        text(ctx, text1, 0, -r * 0.1, r * 0.09, '#ffffff')
        text(ctx, text2, 0, r * 0.1, r * 0.07, '#ffffff')
    fill_ellipse(ctx, 0, 0, 5, 5, '#000')
    ctx.restore()


# ================================================================ S1 record store (hook)
def scene1(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1150, [(0, '#3b2a20'), (1, '#5a4030')])
    # wall of record covers
    rng = random.Random(4)
    for r in range(3):
        for c in range(7):
            x = 100 + c * 128
            y = 240 + r * 140
            fill_rrect(ctx, x, y, 116, 116, 4, rng.choice(['#d62828', '#1d3557', '#f2c14e', '#2a9d8f', '#6a4c93', '#ff7a1a', '#e9e9e9']))
            fill_ellipse(ctx, x + 58, y + 58, 30, 30, '#111', 0.6)
    # floor & crates
    vgrad(ctx, 0, 1050, W, H - 1050, [(0, '#6b5040'), (1, '#3a2a20')])
    for k in range(3):
        x = 120 + k * 300
        fill_rrect(ctx, x, 1180, 240, 150, 8, '#8a5a2b')
        for j in range(8):
            rect(ctx, x + 12 + j * 28, 1130 - (j % 3) * 6, 22, 70, ['#d62828', '#1d3557', '#f2c14e', '#e9e9e9'][j % 4])
    # customer lifting the 1984 record + clerk behind counter
    cust = Person('#8d5524', 'locs', '#120c08', facial='goatee', build=1.05)
    draw_person(ctx, cust, O_(shirt='#d62828', pants='#2f4a72', shoes='#fff', hat=('cap_back', '#111'), tex={'pants': 'denim'}),
                330, 1460, 620, 'r', t, 'cheer_one', 'happy', phase=0.3)
    clerk = Person('#e0ac8a', 'ponytail', '#6b4a2b', female=True)
    fill_rrect(ctx, 620, 1060, 400, 50, 8, '#2b1d14')
    draw_person(ctx, clerk, O_(shirt='#2a9d8f', pants='#1d1d1d', shoes='#fff', fit='regular'), 830, 1400, 560, 'l', t,
                'idle_talk', 'talk', talk=True, phase=0.6, upper_only=True)
    rect(ctx, 640, 1110, 360, 300, '#2b1d14')
    # the record held up: 1984 love song
    lift = ease((t - 1.0) / 1.0)
    vinyl(ctx, 440, 860 - 50 * lift, 110, t, label='#ff4d6d', spin=0.6, text1="DON'T LOOK", text2='ANY FURTHER')
    fill_rrect(ctx, 330, 700 - 60 * lift, 220, 240, 6, '#ff4d6d', 0.0)
    chip(ctx, 'DENNIS EDWARDS • 1984', 720, 860 - 50 * lift, t, 1.4, size=24)
    # floating hearts (love song) turning into lightning (diss)
    for k in range(4):
        tt = (t * 0.5 + k / 4) % 1.0
        hx_, hy_ = 560 + k * 40, 800 - tt * 260
        if tg < 5.0:
            fill_ellipse(ctx, hx_ - 8, hy_, 10, 10, '#ff4d6d', 1 - tt)
            fill_ellipse(ctx, hx_ + 8, hy_, 10, 10, '#ff4d6d', 1 - tt)
            poly(ctx, [(hx_ - 17, hy_ + 3), (hx_ + 17, hy_ + 3), (hx_, hy_ + 22)], '#ff4d6d', 1 - tt)
        else:
            poly(ctx, [(hx_, hy_ - 20), (hx_ - 10, hy_ + 4), (hx_ + 2, hy_ + 4), (hx_ - 6, hy_ + 26), (hx_ + 14, hy_ - 2),
                       (hx_ + 2, hy_ - 2)], THEME['gold'], 1 - tt)
    panel(ctx, [("THE BEAT OF TUPAC'S MOST", '#ffffff', 44), ('SAVAGE DISS TRACK CAME', THEME['gold'], 46),
                ('FROM A 1984 LOVE SONG', '#ff4d6d', 46)], 540, 480, t, w=740)


# ================================================================ S2 Manhattan newsstand, Nov 1994
def scene2(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1100, [(0, '#1b1f33'), (1, '#3a3550')])
    rng = random.Random(21)
    x = 80
    while x < W - 80:
        bw = rng.uniform(110, 170)
        bh = rng.uniform(500, 900)
        rect(ctx, x, 1100 - bh, bw, bh, '#262a40')
        for wy in range(int(1100 - bh + 20), 1090, 30):
            for wx in range(int(x + 12), int(x + bw - 14), 24):
                rect(ctx, wx, wy, 12, 16, '#ffd56b', 0.25 + 0.5 * (rng.random() > 0.4))
        x += bw + 8
    # billboard lights
    fill_rrect(ctx, 120, 300, 340, 140, 10, '#d62828')
    text(ctx, 'MANHATTAN', 290, 370, 46, '#ffffff')
    fill_rrect(ctx, 620, 380, 340, 120, 10, '#1d3557')
    text(ctx, 'NOV 1994', 790, 440, 46, THEME['gold'])
    # street + cabs
    rect(ctx, 0, 1100, W, 200, '#2b2b33')
    for k, spd in enumerate((300, 360)):
        off = (t * spd + k * 600) % (W + 600) - 300
        draw_car(ctx, off if k == 0 else W - off, 1200 + k * 70, 330, '#ffd60a', facing=1 if k == 0 else -1, t=t, speed=spd)
    # steam from manhole
    for k in range(5):
        tt = (t * 0.4 + k / 5) % 1.0
        fill_ellipse(ctx, 880 + math.sin(tt * 6) * 20, 1290 - tt * 300, 40 + tt * 60, 30 + tt * 40, '#ffffff', 0.25 * (1 - tt))
    # sidewalk
    rect(ctx, 0, 1300, W, H - 1300, '#4a4a55')
    # newsstand with headline (shifted inside the phone-safe area)
    ctx.save()
    ctx.translate(70, 0)
    fill_rrect(ctx, 90, 800, 470, 520, 10, '#1f5f3a')
    rect(ctx, 90, 800, 470, 60, '#14402a')
    text(ctx, 'NEWS', 325, 830, 40, '#ffffff')
    for k in range(3):
        fill_rrect(ctx, 115 + k * 148, 890, 132, 170, 4, '#f5f1e6')
        line(ctx, 125 + k * 148, 990, 235 + k * 148, 990, 3, '#999')
    text(ctx, 'RAPPER', 181, 930, 22, '#111')
    text(ctx, 'SHOT IN', 181, 958, 22, '#d62828')
    text(ctx, 'LOBBY', 181, 986, 22, '#111')
    ctx.restore()
    # pedestrian reading the paper, vendor
    reader = Person('#c68a62', 'short', '#2b1d14', facial='stubble')
    draw_person(ctx, reader, O_(shirt='#e9e9e9', jacket='#5a4636', pants='#2b2d42', shoes='#111', fit='regular'), 760, 1560, 600, 'l',
                t, 'phone', 'shock', phase=0.4)
    # newspaper in hands
    fill_rrect(ctx, 655, 1110, 120, 140, 4, '#f5f1e6')
    text(ctx, 'QUAD', 715, 1150, 22, '#111')
    text(ctx, 'STUDIOS', 715, 1180, 20, '#d62828')
    vendor = Person('#5a3424', 'short', '#0d0907', facial='beard', build=1.2)
    draw_person(ctx, vendor, O_(shirt='#d62828', pants='#1d1d1d', shoes='#111', hat=('beanie', '#1d3557'), fit='regular'), 330, 1580,
                580, 'r', t, 'idle_talk', 'worried', talk=True, phase=0.9)
    chip(ctx, 'QUAD STUDIOS • NOV 30, 1994', 540, 560, t, 0.4, size=28)


# ================================================================ S3 press conference: Biggie denies
def scene3(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1200, [(0, '#1d2433'), (1, '#2c3650')])
    # backdrop step-and-repeat (generic)
    for r in range(6):
        for c in range(4):
            text(ctx, 'PRESS', 180 + c * 240 + (r % 2) * 120, 300 + r * 110, 34, '#ffffff', a=0.12)
    # flash bursts
    rng = random.Random(int(t * 6))
    for k in range(2):
        if rng.random() < 0.5:
            fx_, fy_ = rng.uniform(150, 930), rng.uniform(1100, 1400)
            radial_glow(ctx, fx_, fy_, 120, '#ffffff', 0.8)
            sparkle(ctx, fx_, fy_, 30, '#ffffff')
    # podium with mics
    fill_rrect(ctx, 380, 960, 320, 360, 12, '#3a3a44')
    for k in range(5):
        mx = 420 + k * 60
        line(ctx, mx, 960, 540 + (k - 2) * 20, 870, 5, '#666')
        fill_ellipse(ctx, 540 + (k - 2) * 20, 862, 14, 18, ['#d62828', '#1d3557', '#2a9d8f', '#f2c14e', '#111'][k])
    draw_person(ctx, BIGGIE, O_BIGGIE, 540, 1260, 640, 'front', t, 'idle_talk', 'serious', talk=True, phase=0.3)
    fill_rrect(ctx, 380, 980, 320, 340, 12, '#3a3a44')
    text(ctx, 'NEW YORK', 540, 1100, 40, '#ffffff', a=0.6)
    # reporters with cameras (backs)
    rng = random.Random(31)
    for i in range(6):
        P, O = crowd_person(rng)
        O['fit'] = 'regular'
        x = 90 + i * 180
        draw_person(ctx, P, O, x, 1780 + (i % 2) * 40, 600, 'back', t, 'phone' if i % 2 else 'cheer_one', 'neutral', phase=i,
                    upper_only=True)
    chip(ctx, 'TUPAC BLAMES BIGGIE & BAD BOY', 540, 400, t, 0.2, bg='#d62828', fg='#ffffff', size=28)
    if t > 3.3:
        chip(ctx, 'BIGGIE DENIES IT', 540, 480, t, 3.3, size=36)


# ================================================================ S4 prison rec room, 1995: "Who Shot Ya?" on the radio
def scene4(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1200, [(0, '#6b6f6a'), (1, '#4a4e4a')])
    # bars on high window
    fill_rrect(ctx, 600, 260, 360, 220, 6, '#a9c6d8')
    for k in range(8):
        line(ctx, 620 + k * 45, 260, 620 + k * 45, 480, 10, '#3a3a3a')
    rect(ctx, 80, 620, 920, 20, '#3a3a3a', 0.4)
    # floor
    rect(ctx, 0, 1100, W, H - 1100, '#5a5a55')
    # table + radio with sound waves
    fill_rrect(ctx, 180, 1080, 720, 50, 8, '#8a8f99')
    fill_rrect(ctx, 420, 960, 240, 120, 14, '#2b2b2b')
    for k in range(2):
        fill_ellipse(ctx, 470 + k * 140, 1020, 40, 40, '#111')
        fill_ellipse(ctx, 470 + k * 140, 1020, 18 * (1 + 0.15 * abs(math.sin(t * 9))), 18 * (1 + 0.15 * abs(math.sin(t * 9))), '#555')
    line(ctx, 640, 960, 700, 880, 4, '#999')
    for k in range(3):
        r = ((t * 160 + k * 70) % 210) + 40
        ctx.arc(540, 960, r, PI * 1.2, PI * 1.8)
        ctx.set_line_width(5)
        col(ctx, THEME['gold'], max(0, 1 - r / 250))
        ctx.stroke()
    chip(ctx, 'ON THE RADIO: "WHO SHOT YA?"', 540, 800, t, 0.3, size=30)
    # Tupac listening, jaw set; other inmates at cards
    draw_person(ctx, TUPAC, O_TUPAC_PRISON, 780, 1480, 620, 'l', t, 'stand', 'angry', phase=0.2, gaze=(-1, 0.2))
    rng = random.Random(41)
    for k, x in enumerate((240, 410)):
        P, O = crowd_person(rng)
        O.update(shirt='#3a5a40', pants='#3a5a40', jacket=None, hat=None, chain=None, tex={}, fit='regular', hood_up=False)
        draw_person(ctx, P, O, x, 1480, 560, 'r', t, 'desk', 'neutral', phase=k, upper_only=True)
    for k in range(4):
        ctx.save()
        ctx.translate(250 + k * 40, 1072)
        ctx.rotate(-0.2 + k * 0.15)
        fill_rrect(ctx, -16, -22, 32, 44, 4, '#ffffff')
        text(ctx, ['A', 'K', '7', '3'][k], 0, 0, 18, '#d62828' if k % 2 else '#111')
        ctx.restore()
    chip(ctx, '1995', 540, 400, t, 0.2, size=36)


# ================================================================ S5 signed to Death Row: leaving prison, limo waiting
def scene5(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1150, [(0, '#2b3a5a'), (0.7, '#f4a261'), (1, '#ffcf8a')])
    fill_ellipse(ctx, 800, 700, 90, 90, '#ffe8a3')
    # prison wall with razor wire and an opening gate
    rect(ctx, 0, 620, W, 480, '#8a8f99')
    for k in range(30):
        ctx.arc(20 + k * 36, 610, 16, 0, 2 * PI)
        ctx.set_line_width(3)
        col(ctx, '#555')
        ctx.stroke()
    open_ = ease(t / 1.6)
    rect(ctx, 330, 700, 420, 400, '#2b2b2b')
    for k in range(10):
        gx = 340 + k * 42 - open_ * 210 * (1 if k < 5 else -1) * 0
        line(ctx, 340 + k * 42 + (open_ * -200 if k < 5 else open_ * 200), 700, 340 + k * 42 + (open_ * -200 if k < 5 else open_ * 200),
             1100, 8, '#555')
    # road
    rect(ctx, 0, 1100, W, H - 1100, '#3a3a40')
    # white stretch limo + Suge waiting
    draw_car(ctx, 700, 1420, 760, '#f2f2ee', facing=-1, t=t, kind='cadillac', speed=0, lights=False)
    draw_person(ctx, SUGE, O_SUGE, 820, 1560, 620, 'l', t, 'cheer_one' if t > 2.4 else 'stand', 'happy', phase=0.5)
    walk = ease(t / 2.4)
    draw_person(ctx, TUPAC, O_TUPAC_LEAVE, lerp(540, 300, walk), 1560, 620, 'front' if walk > 0.95 else 'l', t,
                'walk' if walk < 0.95 else 'power', 'happy', phase=0.2)
    chip(ctx, 'SIGNED TO DEATH ROW RECORDS', 540, 410, t, 0.5, bg='#d62828', fg='#ffffff', size=28)


# ================================================================ S6 Johnny "J" builds the beat
def scene6(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1200, [(0, '#1e1b2e'), (1, '#2e2a44')])
    # LED strip + acoustic foam
    for k in range(9):
        for j in range(2):
            fill_rrect(ctx, 90 + k * 100, 250 + j * 100, 90, 90, 6, '#3a3550')
    for k in range(10):
        fill_ellipse(ctx, 100 + k * 100, 470, 10, 10, MARQUEE_COLORS[(k + int(t * 4)) % 8])
    # record crates
    for k in range(4):
        fill_rrect(ctx, 80 + k * 140, 560, 120, 120, 6, '#8a5a2b')
        for j in range(6):
            rect(ctx, 88 + k * 140 + j * 18, 530, 14, 60, ['#d62828', '#1d3557', '#f2c14e', '#e9e9e9'][(j + k) % 4])
    # turntable spinning the 1984 record
    fill_rrect(ctx, 620, 560, 360, 240, 14, '#2b2b2b')
    vinyl(ctx, 780, 680, 100, t, label='#ff4d6d', spin=3.3, text1="DON'T LOOK", text2='ANY FURTHER')
    line(ctx, 930, 590, 850, 690, 8, '#c9ccd1')
    # bassline waveform on a monitor
    fill_rrect(ctx, 150, 740, 420, 200, 10, '#111')
    ctx.move_to(170, 840)
    for i in range(80):
        x = 170 + i * 5
        y = 840 + math.sin(i * 0.35 + t * 8) * 40 * abs(math.sin(i * 0.07 + t))
        ctx.line_to(x, y)
    ctx.set_line_width(3)
    col(ctx, '#3ae0ff')
    ctx.stroke()
    text(ctx, 'BASSLINE + DRUMS', 360, 760, 22, THEME['gold'])
    # floor + desk
    rect(ctx, 0, 1150, W, H - 1150, '#2a2430')
    # Johnny "J" tapping drum-machine pads, Tupac nodding
    draw_person(ctx, TUPAC, O_TUPAC, 820, 1440, 560, 'l', t, 'clap', 'happy', phase=0.4)
    draw_person(ctx, JOHNNYJ, O_JJ, 360, 1480, 600, 'r', t, 'desk', 'happy', phase=0.2, upper_only=True)
    fill_rrect(ctx, 60, 1180, 700, 60, 10, '#4a3a2a')
    rect(ctx, 80, 1240, 660, 240, '#3a2c20')
    # drum machine with lit pads
    fill_rrect(ctx, 380, 1110, 260, 80, 8, '#d9d9d9')
    for i in range(4):
        for j in range(2):
            on = int(t * 8 + i + j * 2) % 4 == 0
            fill_rrect(ctx, 395 + i * 60, 1120 + j * 34, 50, 28, 4, '#ff7a1a' if on else '#555')
    chip(ctx, 'PRODUCER: JOHNNY "J"', 540, 505, t, 0.3, size=28)


# ================================================================ S7 Can-Am live room: Tupac + Outlawz record
def scene7(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1200, [(0, '#3a2414'), (1, '#5a3a22')])
    # wood slats + red recording light
    for k in range(14):
        rect(ctx, 60 + k * 70, 230, 50, 870, '#6b4426')
    on = int(t * 2) % 2
    fill_rrect(ctx, 420, 370, 240, 70, 12, '#d62828' if on else '#5a1010')
    text(ctx, 'RECORDING', 540, 405, 30, '#ffffff')
    fill_rrect(ctx, 260, 460, 560, 70, 10, '#111')
    text(ctx, 'CAN-AM STUDIOS • TARZANA, CA', 540, 495, 28, THEME['gold'])
    rect(ctx, 0, 1100, W, H - 1100, '#2b1d14')
    # Outlawz behind, hyping (each named)
    draw_person(ctx, FATAL, O_FATAL, 260, 1360, 540, 'r', t, 'cheer_one', 'cheer', phase=0.1)
    draw_person(ctx, KADAFI, O_KADAFI, 820, 1360, 530, 'l', t, 'clap', 'cheer', phase=0.6)
    draw_person(ctx, EDI, O_EDI, 690, 1300, 500, 'l', t, 'cheer_one', 'happy', phase=1.1)
    # mic + pop filter, Tupac rapping
    line(ctx, 450, 1400, 450, 860, 8, '#888')
    fill_ellipse(ctx, 450, 840, 26, 36, '#9aa0a6')
    ctx.arc(420, 850, 42, 0, 2 * PI)
    ctx.set_line_width(4)
    col(ctx, '#222', 0.7)
    ctx.stroke()
    draw_person(ctx, TUPAC, O_TUPAC, 540, 1440, 640, 'l', t, 'idle_talk', 'angry', talk=True, phase=0.3)
    # who the track calls out
    if t > 4.9:
        chip(ctx, 'CALLING OUT: BIGGIE • PUFF • MOBB DEEP', 540, 590, t, 4.9, bg='#d62828', fg='#ffffff', size=22)


# ================================================================ S8 June 4, 1996: the B-side drops, LA boulevard
def scene8(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1150, [(0, '#3a1d5a'), (0.6, '#ff7a59'), (1, '#ffd29a')])
    fill_ellipse(ctx, 540, 900, 140, 140, '#ffe08a')
    for k, x in enumerate((90, 300, 780, 990)):
        hh = 520 + (k % 2) * 80
        line(ctx, x, 1150, x + 20 * math.sin(t + k), 1150 - hh, 10, '#2a1a20')
        for j in range(7):
            a = -PI / 2 + (j - 3) * 0.45 + 0.05 * math.sin(t * 2 + j)
            line(ctx, x + 20 * math.sin(t + k), 1150 - hh, x + math.cos(a) * 110, 1150 - hh + math.sin(a) * 50 + 40, 10, '#2a1a20')
    rect(ctx, 0, 1150, W, 260, '#2b2b33')
    for i in range(8):
        rect(ctx, i * 150, 1270, 90, 8, '#e9d36b', 0.8)
    rect(ctx, 0, 1410, W, H - 1410, '#4a4450')
    # lowrider hopping (hydraulics)
    hop = max(0, math.sin(t * 5)) * 40
    ctx.save()
    ctx.translate(0, -hop)
    draw_car(ctx, 560, 1330, 700, '#6a1b9a', facing=1, t=t, speed=0, lights=True)
    ctx.restore()
    # cassette single + speaker waves
    fill_rrect(ctx, 640, 520, 260, 160, 12, '#111')
    fill_rrect(ctx, 660, 540, 220, 70, 6, '#f5f1e6')
    text(ctx, 'HOW DO U WANT IT', 770, 562, 16, '#111')
    text(ctx, "B-SIDE: HIT 'EM UP", 770, 590, 16, '#d62828')
    for k in range(2):
        ctx.save()
        ctx.translate(720 + k * 100, 645)
        ctx.rotate(t * 3)
        fill_ellipse(ctx, 0, 0, 18, 18, '#555')
        for j in range(6):
            a = j * PI / 3
            line(ctx, 0, 0, math.cos(a) * 14, math.sin(a) * 14, 2, '#ddd')
        ctx.restore()
    # people on the curb nodding along
    rng = random.Random(81)
    for k, x in enumerate((230, 380, 720, 860)):
        P, O = crowd_person(rng)
        O['fit'] = 'baggy'
        draw_person(ctx, P, O, x, 1640, 520, 'front' if k % 2 else 'r', t, 'dance' if k % 2 else 'cheer_one', 'happy', phase=k)
    chip(ctx, 'JUNE 4, 1996', 540, 410, t, 0.2, size=40)


# ================================================================ S9 hip-hop history exhibit
def scene9(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1200, [(0, '#efe9dc'), (1, '#d8d0bf')])
    text(ctx, 'FAMOUS DISS TRACKS', 540, 420, 40, '#d62828')
    ctx.save()
    ctx.translate(0, 70)
    # framed plaques
    for k, x in enumerate((140, 420, 700)):
        fill_rrect(ctx, x, 440, 240, 300, 8, '#2b2b2b')
        rect(ctx, x + 14, 454, 212, 272, '#111')
        vinyl(ctx, x + 120, 560, 70, t * (1 if k == 1 else 0.2), label=['#1d3557', '#d62828', '#2a9d8f'][k], spin=0.8)
        if k == 1:
            text(ctx, "HIT 'EM UP", x + 120, 680, 28, THEME['gold'])
            text(ctx, '2PAC • 1996', x + 120, 712, 20, '#ffffff')
            radial_glow(ctx, x + 120, 560, 200, '#ffd56b', 0.25 + 0.1 * math.sin(t * 3))
    ctx.restore()
    # spotlight cones
    for x in (260, 540, 820):
        g = cairo.LinearGradient(x, 230, x, 760)
        g.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.25)
        g.add_color_stop_rgba(1, 1, 0.95, 0.75, 0.0)
        poly(ctx, [(x - 20, 230), (x + 20, 230), (x + 140, 760), (x - 140, 760)])
        ctx.set_source(g)
        ctx.fill()
    rect(ctx, 0, 1100, W, H - 1100, '#b8ab92')
    # listening station + visitors with headphones
    fill_rrect(ctx, 420, 900, 240, 220, 10, '#2b2b2b')
    fill_rrect(ctx, 440, 920, 200, 110, 6, '#3ae0ff')
    text(ctx, 'PRESS ▶', 540, 975, 30, '#111')
    rng = random.Random(91)
    for k, (x, fc) in enumerate(((240, 'r'), (720, 'l'), (850, 'l'))):
        P, O = crowd_person(rng)
        O['fit'] = 'regular'
        draw_person(ctx, P, O, x, 1560, 600, fc, t, 'stand' if k else 'cheer_one', 'happy', phase=k)
        hx_, hy_ = x, 1560 - 600 * 0.915
        ctx.arc(hx_, hy_ - 10, 56, PI * 1.05, PI * 1.95)
        ctx.set_line_width(10)
        col(ctx, '#111')
        ctx.stroke()
    chip(ctx, 'ONE OF THE MOST FAMOUS', 540, 870, t, 0.3, bg='#111', size=26)


# ================================================================ S10 outro: glowing jukebox (no humans)
def scene10(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#120a1a'), (1, '#2a0a12')])
    for k in range(16):
        a = t * 0.25 + k * 2 * PI / 16
        ctx.move_to(540, 1150)
        ctx.line_to(540 + math.cos(a - 0.05) * 1400, 1150 + math.sin(a - 0.05) * 1400)
        ctx.line_to(540 + math.cos(a + 0.05) * 1400, 1150 + math.sin(a + 0.05) * 1400)
        ctx.close_path()
        col(ctx, THEME['gold'] if k % 2 else THEME['red'], 0.08)
        ctx.fill()
    # jukebox body
    cx_, top = 540, 820
    ctx.move_to(cx_ - 230, 1500)
    ctx.line_to(cx_ - 230, top + 200)
    ctx.curve_to(cx_ - 230, top - 60, cx_ + 230, top - 60, cx_ + 230, top + 200)
    ctx.line_to(cx_ + 230, 1500)
    ctx.close_path()
    col(ctx, '#5a1a1a')
    ctx.fill()
    # bubble tubes with color cycling
    for side in (-1, 1):
        for i in range(9):
            y = top + 120 + i * 40
            c = MARQUEE_COLORS[(i + int(t * 5)) % 8]
            fill_ellipse(ctx, cx_ + side * 200, y, 14, 14, c, 0.9)
            radial_glow(ctx, cx_ + side * 200, y, 30, c, 0.3)
    # spinning record window
    fill_rrect(ctx, cx_ - 150, top + 80, 300, 220, 20, '#111')
    vinyl(ctx, cx_, top + 190, 90, t, label=THEME['red'], spin=3)
    # selection card
    fill_rrect(ctx, cx_ - 150, top + 330, 300, 90, 8, '#f5f1e6')
    text(ctx, "A1  HIT 'EM UP", cx_, top + 360, 24, '#111')
    text(ctx, '2PAC • 1996', cx_, top + 395, 20, '#d62828')
    # speaker grille pulse
    pulse = 1 + 0.06 * abs(math.sin(t * 9))
    fill_ellipse(ctx, cx_, top + 560, 130 * pulse, 90 * pulse, '#2b0a0a')
    for k in range(6):
        line(ctx, cx_ - 110, top + 500 + k * 24, cx_ + 110, top + 500 + k * 24, 3, '#7a2a2a')
    lines = [('Stay tuned to', '#ffffff', 60), ('gangstashorts', THEME['gold'], 96),
             ('for more Hip Hop', '#ffffff', 60), ("legends' stories!", '#ff4d6d', 66)]
    for k, (s, c, sz) in enumerate(lines):
        p = ease_out_back(clamp((t - 0.1 - k * 0.15) / 0.45))
        ctx.save()
        ctx.translate(540, 420 + k * 95)
        ctx.scale(p, p)
        text(ctx, s, 0, 0, sz, c, outline='#000000', ow=7, shadow=True)
        ctx.restore()


SLIDES = [
    dict(name='01_hook', title='FANS MISS THIS', start=0.0, end=8.3, fn=scene1, trivia=True),
    dict(name='02_manhattan_1994', title='MANHATTAN, 1994', start=8.3, end=15.1, fn=scene2),
    dict(name='03_the_blame', title='THE BLAME', start=15.1, end=19.9, fn=scene3),
    dict(name='04_who_shot_ya', title='"WHO SHOT YA?"', start=19.9, end=25.2, fn=scene4),
    dict(name='05_death_row', title='DEATH ROW', start=25.2, end=28.9, fn=scene5),
    dict(name='06_the_beat', title='THE BEAT', start=28.9, end=36.2, fn=scene6),
    dict(name='07_the_recording', title='THE RECORDING', start=36.2, end=44.6, fn=scene7),
    dict(name='08_the_drop', title='THE DROP', start=44.6, end=49.6, fn=scene8),
    dict(name='09_history', title='HIP HOP HISTORY', start=49.6, end=54.0, fn=scene9),
    dict(name='10_stay_tuned', title='STAY TUNED', start=54.0, end=59.0, fn=scene10),
]
