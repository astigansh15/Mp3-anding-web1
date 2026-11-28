"""Scenes for: Myth busted - Dr. Dre didn't discover Eminem at the Rap Olympics."""
import random
from engine import *
from scenes_missy import chip, panel, O_

PREFIX = 'gangstashorts_dre_eminem'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#ffd166', red='#ef476f', black='#0b0b12')

EM_DARK = Person('#f1c27d', 'buzz', '#4a3426', eye='#4a6fa5', build=0.95)
EM_BLOND = Person('#f1c27d', 'buzz', '#f3e5ab', eye='#4a6fa5', build=0.95)
DRE = Person('#4f2c1d', 'short', '#0d0907', facial='goatee', build=1.25)
IOVINE = Person('#e0ac8a', 'short', '#4a3426', glasses=True, build=0.95, age=1)
DEAN = Person('#f1c27d', 'short', '#6b4a2b', build=0.95)
OTHERWIZE = Person('#6b3e26', 'cornrows', '#0d0907', build=1.0)

O_EM_97 = O_(shirt='#ffffff', pants='#3d5a80', shoes='#fff', tag='EMINEM', fit='baggy', hat=('beanie', '#1d3557'),
             tex={'pants': 'denim', 'hat': 'ribbed'})
O_EM_98 = O_(shirt='#1d1d1d', jacket='#6c757d', pants='#3d5a80', shoes='#fff', tag='EMINEM', fit='baggy', hood=True,
             tex={'pants': 'denim'})
O_EM_99 = O_(shirt='#ffffff', pants='#3d5a80', shoes='#fff', chain='silver', pendant='EMINEM', fit='baggy', tex={'pants': 'denim'})
O_DRE = O_(shirt='#111111', pants='#1d1d1d', shoes='#fff', chain='gold', pendant='DR. DRE', fit='baggy', acc=('shades',))
O_IOVINE = O_(shirt='#2b2d42', pants='#3d3d3d', shoes='#111', tag='JIMMY IOVINE', hat=('cap', '#111'), collar=True)
O_DEAN = O_(shirt='#a8dadc', pants='#457b9d', shoes='#fff', tag='DEAN · INTERN', collar=True, fit='baggy')
O_OTHERWIZE = O_(shirt='#e63946', pants='#1d1d1d', shoes='#fff', tag='OTHERWIZE', fit='baggy')


def cassette(ctx, x, y, s, t, label='SLIM SHADY EP', a=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    fill_rrect(ctx, -110, -70, 220, 140, 12, '#222', a)
    fill_rrect(ctx, -95, -58, 190, 70, 6, '#f1faee', a)
    text(ctx, label, 0, -40, 20, '#111')
    for cx_ in (-45, 45):
        ctx.save()
        ctx.translate(cx_, 30)
        ctx.rotate(t * 4)
        fill_ellipse(ctx, 0, 0, 22, 22, '#555', a)
        for k in range(6):
            ctx.rotate(PI / 3)
            rect(ctx, -2, -20, 4, 8, '#222', a)
        ctx.restore()
    ctx.restore()


def bus(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#2b2d42'), (1, '#1b1b2f')])
    for k in range(3):
        x = 190 + k * 240
        fill_rrect(ctx, x, 420, 200, 230, 14, '#8ecae6')
        for j in range(4):
            xx = x + ((j * 70 - t * 260) % 260) - 30
            rect(ctx, xx, 520 + j * 18, 40, 120 - j * 18, '#023047', 0.5)
    line(ctx, 160, 700, 920, 700, 10, '#adb5bd')
    for x in (300, 540, 780):
        line(ctx, x, 700, x, 1250, 6, '#adb5bd')
    rect(ctx, 0, 1250, W, H - 1250, '#3a3a4a')
    fill_rrect(ctx, 180, 1150, 320, 150, 20, '#e76f51')
    fill_rrect(ctx, 580, 1150, 320, 150, 20, '#e76f51')


# ================================================================ S1 city bus: two fans debate the myth
def scene1(ctx, t, tg):
    bus(ctx, t)
    a = Person('#8d5524', 'cornrows', '#120c08')
    b = Person('#e0ac8a', 'ponytail', '#6b4a2b', female=True, lashes=True)
    draw_person(ctx, a, O_(shirt='#ffb703', pants='#1d3557', shoes='#fff', hat=('cap_back', '#111'), fit='baggy'), 340, 1500, 540,
                'r', t, 'phone' if t < 3 else 'point', 'happy', talk=t < 3.2, phase=0.1)
    draw_person(ctx, b, O_(shirt='#8338ec', pants='#264653', shoes='#fff', collar=True), 740, 1500, 520, 'l', t,
                'shrug' if t > 3.2 else 'stand', 'serious', talk=t > 3.4, phase=0.4)
    fill_rrect(ctx, 400, 760, 280, 170, 16, '#111')
    text(ctx, '"DRE FOUND EM', 540, 810, 26, '#fff')
    text(ctx, 'AT THE RAP OLYMPICS"', 540, 850, 24, '#fff')
    if t > 3.4:
        line(ctx, 420, 800, 660, 880, 8, THEME['red'])
        line(ctx, 660, 800, 420, 880, 8, THEME['red'])
        chip(ctx, 'MYTH', 540, 960, t, 3.4, bg=THEME['red'], fg='#fff', size=32)


# ================================================================ S2 Rap Olympics battle, LA 1997: Eminem finishes second
def scene2(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3c096c'), (1, '#10002b')])
    fill_rrect(ctx, 200, 390, 680, 120, 10, '#ffd166')
    text(ctx, 'RAP OLYMPICS', 540, 435, 44, '#10002b')
    text(ctx, 'LOS ANGELES • 1997', 540, 485, 26, '#10002b')
    rect(ctx, 140, 1130, 800, 50, '#240046')
    for k in range(5):
        radial_glow(ctx, 220 + k * 160, 560, 90, '#c77dff', 0.25 + 0.2 * abs(math.sin(t * 3 + k)))
    draw_person(ctx, EM_DARK, O_EM_97, 360, 1130, 450, 'r', t, 'mic', 'angry', talk=t < 4.5, phase=0.1)
    draw_person(ctx, OTHERWIZE, O_OTHERWIZE, 720, 1130, 460, 'l', t, 'mic' if t < 4.5 else 'cheer', 'talk' if t < 4.5 else 'cheer',
                talk=t < 4.5, phase=0.5)
    if t > 4.6:
        fill_rrect(ctx, 330, 560, 420, 160, 12, '#000', 0.85)
        text(ctx, '1ST  OTHERWIZE', 540, 610, 32, THEME['gold'])
        text(ctx, '2ND  EMINEM', 540, 670, 32, '#ffffff')
    rng = random.Random(21)
    for row in range(2):
        for i in range(6):
            P, O = crowd_person(rng)
            O['fit'] = 'baggy'
            draw_person(ctx, P, O, 200 + i * 140 + row * 70, 1720 + row * 150, 480, 'back', t, 'hands_up' if (i + row) % 2 else 'cheer',
                        'happy', phase=i + row, upper_only=True)


# ================================================================ S3 back exit at night: the intern asks for the tape
def scene3(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1200, [(0, '#0b132b'), (1, '#1c2541')])
    rect(ctx, 160, 420, 760, 780, '#2b2d42')
    for r in range(8):
        for c in range(9):
            fill_rrect(ctx, 168 + c * 84, 430 + r * 96, 76, 88, 3, '#353a52' if (r + c) % 2 else '#30354b')
    fill_rrect(ctx, 460, 860, 160, 340, 6, '#11131c')
    radial_glow(ctx, 540, 840, 160, '#ffd166', 0.5)
    fill_ellipse(ctx, 540, 840, 22, 12, '#ffd166')
    text(ctx, 'STAGE DOOR', 540, 900, 22, '#ffd166')
    rect(ctx, 0, 1200, W, H - 1200, '#22223b')
    give = t > 3.8
    draw_person(ctx, DEAN, O_DEAN, 330, 1540, 540, 'r', t, 'idle_talk' if not give else 'push', 'happy', talk=t < 3.8, phase=0.2)
    draw_person(ctx, EM_DARK, O_EM_97, 750, 1540, 560, 'l', t, 'stand' if not give else 'push', 'serious', phase=0.6)
    if give:
        p = clamp((t - 3.8) / 1.5)
        cassette(ctx, lerp(650, 450, p), 1210, 0.55, t)
    chip(ctx, 'AFTER THE BATTLE', 540, 450, t, 0.3, size=28)


# ================================================================ S4 label mailroom stacked with demo tapes: to Jimmy Iovine
def scene4(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#e9ecef'), (1, '#adb5bd')])
    for s in range(4):
        rect(ctx, 170, 420 + s * 190, 740, 14, '#6c584c')
        rng = random.Random(s)
        x = 180
        while x < 890:
            w = rng.choice([30, 36, 42])
            rect(ctx, x, 420 + s * 190 - 120, w - 4, 120, rng.choice(['#e63946', '#457b9d', '#1d3557', '#ffb703', '#2a9d8f', '#6d597a']))
            x += w
    chip(ctx, 'DEMO TAPES', 540, 450, t, 0.2, size=28)
    rect(ctx, 0, 1220, W, H - 1220, '#6c757d')
    hand = t > 2.0
    draw_person(ctx, DEAN, O_DEAN, 330, 1540, 540, 'r', t, 'push' if hand else 'walk', 'happy', phase=0.2)
    draw_person(ctx, IOVINE, O_IOVINE, 760, 1540, 560, 'l', t, 'stand' if t < 3.0 else 'push', 'serious' if t < 4 else 'happy', phase=0.5)
    p = clamp((t - 2.0) / 1.4)
    cassette(ctx, lerp(450, 640, p), 1210, 0.55, t)
    if t > 3.4:
        chip(ctx, "THE LABEL'S BOSS", 760, 860, t, 3.4, bg=THEME['gold'], fg='#111', size=26)


# ================================================================ S5 garage home studio at Dre's house: the tape plays
def scene5(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3d2b1f'), (1, '#1a120b')])
    # rolled-up garage door + string lights
    for k in range(8):
        rect(ctx, 160, 380 + k * 40, 760, 34, '#6b4428' if k % 2 else '#7f5539')
    for k in range(12):
        fill_ellipse(ctx, 190 + k * 64, 720 + 10 * math.sin(k), 8, 8, '#ffd166', 0.6 + 0.4 * abs(math.sin(t * 3 + k)))
    # tape deck + big speakers pulsing
    fill_rrect(ctx, 420, 1000, 240, 120, 10, '#222')
    cassette(ctx, 540, 1060, 0.45, t)
    for x in (230, 850):
        fill_rrect(ctx, x - 70, 840, 140, 280, 10, '#111')
        r = 46 + 6 * abs(math.sin(t * 9))
        fill_ellipse(ctx, x, 920, r * 0.6, r * 0.6, '#333')
        fill_ellipse(ctx, x, 1040, r, r, '#333')
    rect(ctx, 0, 1220, W, H - 1220, '#4a3728')
    draw_person(ctx, IOVINE, O_IOVINE, 330, 1560, 540, 'r', t, 'point', 'happy', phase=0.2)
    draw_person(ctx, DRE, O_DRE, 760, 1560, 600, 'l', t, 'stand' if t < 2.0 else 'hands_up', 'shock' if t > 2.0 else 'serious', phase=0.6)
    chip(ctx, "AT DRE'S HOUSE", 540, 450, t, 0.2, size=28)
    if t > 2.0:
        chip(ctx, 'ASKS TO MEET HIM', 760, 820, t, 2.0, bg=THEME['gold'], fg='#111', size=26)


# ================================================================ S6 1998 signing -> 1999 platinum plaque
def scene6(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#0b0b12'), (1, '#1b1b2f')])
    if t < 4.5:
        fill_rrect(ctx, 220, 400, 640, 140, 10, '#111')
        text(ctx, 'AFTERMATH', 540, 450, 54, '#ffffff')
        text(ctx, '1998', 540, 510, 28, THEME['gold'])
        fill_rrect(ctx, 260, 1100, 560, 70, 10, '#5a3a22')
        fill_rrect(ctx, 430, 1060, 220, 50, 4, '#f8f9fa')
        line(ctx, 470, 1085, 470 + 120 * clamp((t - 1.5) / 1.2), 1085, 3, '#1d3557')
        draw_person(ctx, DRE, O_DRE, 300, 1520, 560, 'r', t, 'clap' if t > 2.8 else 'point', 'happy', phase=0.2)
        draw_person(ctx, EM_DARK, O_EM_98, 760, 1520, 540, 'l', t, 'write' if t < 2.8 else 'cheer_one', 'happy', phase=0.5)
        chip(ctx, 'SIGNED', 540, 640, t, 2.8, bg=THEME['red'], fg='#fff', size=34)
    else:
        tt = t - 4.5
        p = ease_out_back(clamp(tt / 0.5))
        ctx.save()
        ctx.translate(540, 700)
        ctx.scale(p, p)
        fill_rrect(ctx, -230, -260, 460, 380, 14, '#3a3a3a')
        fill_rrect(ctx, -210, -240, 420, 340, 10, '#111')
        fill_ellipse(ctx, 0, -100, 120, 120, '#e5e5e5')
        fill_ellipse(ctx, 0, -100, 40, 40, '#9a9a9a')
        text(ctx, 'THE SLIM SHADY LP', 0, 50, 28, '#ffffff')
        text(ctx, '1999', 0, 88, 24, THEME['gold'])
        ctx.restore()
        draw_person(ctx, EM_BLOND, O_EM_99, 540, 1560, 600, 'front', t, 'victory', 'cheer', phase=0.3)
        rng = random.Random(9)
        for k in range(30):
            x = rng.uniform(170, 910)
            y = (rng.uniform(380, 1500) + tt * 300) % 1150 + 380
            rect(ctx, x, y, 10, 16, rng.choice(['#ffd166', '#ef476f', '#06d6a0', '#118ab2']))


# ================================================================ S7 verdict: back on the bus, myth corrected
def scene7(ctx, t, tg):
    bus(ctx, t)
    a = Person('#8d5524', 'cornrows', '#120c08')
    b = Person('#e0ac8a', 'ponytail', '#6b4a2b', female=True, lashes=True)
    draw_person(ctx, a, O_(shirt='#ffb703', pants='#1d3557', shoes='#fff', hat=('cap_back', '#111'), fit='baggy'), 340, 1500, 540,
                'r', t, 'shrug', 'shock', phase=0.1)
    draw_person(ctx, b, O_(shirt='#8338ec', pants='#264653', shoes='#fff', collar=True), 740, 1500, 520, 'l', t, 'point', 'happy',
                talk=True, phase=0.4)
    cassette(ctx, 540, 820, 0.9, t)
    if t > 1.4:
        chip(ctx, 'A TAPE + AN INTERN', 540, 980, t, 1.4, bg=THEME['gold'], fg='#111', size=30)


# ================================================================ S8 outro: cassette unspooling (no humans)
def scene8(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#0b0b12'), (1, '#240046')])
    cassette(ctx, 540, 1150, 1.8, t, label='GANGSTASHORTS')
    for k in range(40):
        a = k * 0.35 + t
        ctx.arc(540 + math.cos(a) * 20, 1350 + k * 6, 4, 0, 2 * PI)
        col(ctx, '#6b4428', 0.6)
        ctx.fill()
    lines = [('Stay tuned to', '#ffffff', 58), ('gangstashorts', THEME['gold'], 92),
             ('for more Hip Hop', '#ffffff', 58), ("legends' stories!", THEME['red'], 62)]
    for k, (s, c, sz) in enumerate(lines):
        pp = ease_out_back(clamp((t - 0.1 - k * 0.15) / 0.45))
        ctx.save()
        ctx.translate(540, 440 + k * 95)
        ctx.scale(pp, pp)
        text(ctx, s, 0, 0, sz, c, outline='#000000', ow=7, shadow=True)
        ctx.restore()


SLIDES = [
    dict(name='01_hook', title='THE MYTH', start=0.0, end=8.3, fn=scene1, trivia=True),
    dict(name='02_rap_olympics', title='SECOND PLACE', start=8.3, end=16.55, fn=scene2),
    dict(name='03_the_intern', title='THE INTERN', start=16.55, end=23.85, fn=scene3),
    dict(name='04_the_mailroom', title='THE TAPE', start=23.85, end=30.45, fn=scene4),
    dict(name='05_dres_house', title='DRE HEARS IT', start=30.45, end=35.7, fn=scene5),
    dict(name='06_the_deal', title='THE DEAL', start=35.7, end=45.3, fn=scene6),
    dict(name='07_the_truth', title='THE TRUTH', start=45.3, end=50.05, fn=scene7),
    dict(name='08_stay_tuned', title='STAY TUNED', start=50.05, end=55.2, fn=scene8),
]
