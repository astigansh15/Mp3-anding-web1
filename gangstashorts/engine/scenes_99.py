"""Scenes for: Myth busted - the B-word in "99 Problems" isn't a woman."""
import random
from engine import *
from scenes_missy import chip, panel, O_

PREFIX = 'gangstashorts_99_problems'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#e9c46a', red='#d62828', black='#0d0d0d')

JAY = Person('#5a3424', 'edgeup', '#0d0907', build=1.0)
RUBIN = Person('#f1c27d', 'long', '#8d8d8d', facial='beard', build=1.25, glasses=True, beard_color='#9a9a9a')
ROCK = Person('#4f2c1d', 'short', '#0d0907', facial='mustache', build=0.9)
WEST = Person('#6b3e26', 'afro', '#bdbdbd', facial='beard', glasses=True, beard_color='#bdbdbd', build=1.0, age=1)

O_JAY_04 = O_(shirt='#f1faee', jacket='#1d3557', pants='#264653', shoes='#fff', chain='gold', pendant='JAY-Z', collar=True,
              hat=('cap', '#111'), fit='regular')
O_JAY_94 = O_(shirt='#2b2d42', pants='#3d5a80', shoes='#fff', tag='JAY-Z', fit='baggy', sleeves='long', tex={'pants': 'denim'})
O_JAY_SUIT = O_(shirt='#ffffff', jacket='#111111', pants='#111111', shoes='#111', tie='#111', tag='JAY-Z', fit='slim',
                tex={'jacket': 'wool'})
O_RUBIN = O_(shirt='#111', pants='#2b2b2b', shoes='#555', tag='RICK RUBIN', acc=('shades',), fit='regular')
O_ROCK = O_(shirt='#e9c46a', jacket='#264653', pants='#111', shoes='#111', tag='CHRIS ROCK', collar=True)
O_WEST = O_(shirt='#ffffff', jacket='#111111', pants='#111111', shoes='#111', tie='#111', tag='CORNEL WEST', fit='slim',
            tex={'jacket': 'wool'})


def dog(ctx, x, y, s, t, facing=1, sniff=True):
    """Simple German-shepherd-style police dog, side view."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(facing * s, s)
    bob = math.sin(t * 10) * 3 if sniff else 0
    for lx in (-50, -30, 35, 55):
        line(ctx, lx, 0, lx + 4 * math.sin(t * 8 + lx), 60, 12, '#2b1d14')
    fill_ellipse(ctx, 0, -10, 85, 38, '#8b5a2b')
    fill_ellipse(ctx, 10, -25, 60, 22, '#2b1d14')
    line(ctx, -80, -20, -120, -55 + 6 * math.sin(t * 6), 12, '#8b5a2b')
    fill_ellipse(ctx, 95, -40 + bob, 34, 28, '#8b5a2b')
    fill_ellipse(ctx, 128, -32 + bob, 22, 14, '#2b1d14')
    poly(ctx, [(85, -62 + bob), (95, -95 + bob), (108, -60 + bob)], '#2b1d14')
    fill_ellipse(ctx, 102, -48 + bob, 5, 5, '#111')
    fill_ellipse(ctx, 148, -34 + bob, 6, 5, '#111')
    rect(ctx, 60, -28, 30, 10, '#d62828')
    ctx.restore()


# ================================================================ S1 karaoke bar: fans sing the hook "wrong"
def scene1(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#240046'), (1, '#10002b')])
    fill_rrect(ctx, 220, 420, 640, 330, 12, '#000')
    text(ctx, '"99 PROBLEMS"', 540, 500, 54, THEME['gold'], outline='#000', ow=4)
    text(ctx, 'KARAOKE NIGHT', 540, 560, 28, '#c77dff')
    if t < 5.0:
        text(ctx, 'THE B-WORD = A WOMAN?', 540, 650, 34, '#ffffff', outline='#000', ow=4)
    else:
        text(ctx, 'THE B-WORD = A WOMAN?', 540, 650, 34, '#777777')
        line(ctx, 330, 650, 750, 650, 8, THEME['red'])
        chip(ctx, 'NOT IN THE STORY VERSE', 540, 705, t, 5.0, bg=THEME['red'], fg='#fff', size=26)
    for k in range(8):
        a = -PI / 2 + (k - 3.5) * 0.18 + 0.1 * math.sin(t * 2 + k)
        line(ctx, 540, 820, 540 + math.cos(a) * 900, 820 + math.sin(a) * -40 + 700, 3, '#c77dff', 0.15)
    rect(ctx, 0, 1150, W, H - 1150, '#3c096c')
    singer = Person('#c68642', 'curly', '#1a120c', female=True, lashes=True, earrings='hoop_gold')
    draw_person(ctx, singer, O_(shirt='#ffafcc', pants='#1d3557', shoes='#fff', collar=True), 540, 1150, 340, 'front', t, 'mic',
                'cheer', talk=True, phase=0.2)
    rng = random.Random(8)
    for i in range(6):
        P, O = crowd_person(rng)
        draw_person(ctx, P, O, 210 + i * 132, 1760, 470, 'back', t, 'cheer' if i % 2 else 'hands_up', 'happy', phase=i * 0.4,
                    upper_only=True)


# ================================================================ S2 comedy club: Chris Rock pitches the idea to Rick Rubin
def scene2(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3a0d0d'), (1, '#120404')])
    for r in range(10):
        for c in range(9):
            fill_rrect(ctx, 160 + c * 92 + (r % 2) * 46, 380 + r * 46, 84, 38, 3, '#7a2e1f' if (r + c) % 3 else '#6a2618')
    radial_glow(ctx, 540, 640, 300, '#ffd166', 0.25)
    # neon "COMEDY" sign (generic)
    text(ctx, 'COMEDY CLUB', 540, 470, 46, '#ff4d6d' if int(t * 2) % 2 else '#ff8fa3', outline='#000', ow=4)
    # record sleeve on the table: Ice-T's 1993 song
    rect(ctx, 0, 1180, W, H - 1180, '#1b0a0a')
    fill_rrect(ctx, 260, 1150, 560, 40, 10, '#5a3a22')
    fill_rrect(ctx, 470, 1060, 140, 100, 6, '#111')
    text(ctx, 'ICE-T', 540, 1090, 26, THEME['gold'])
    text(ctx, '1993', 540, 1130, 22, '#fff')
    draw_person(ctx, ROCK, O_ROCK, 330, 1520, 560, 'r', t, 'idle_talk', 'happy', talk=True, phase=0.1)
    draw_person(ctx, RUBIN, O_RUBIN, 760, 1520, 580, 'l', t, 'stand' if t < 4 else 'clap', 'happy', phase=0.4)
    if t > 3.2:
        chip(ctx, 'FLIP ICE-T\'S "99 PROBLEMS"', 540, 640, t, 3.2, size=26)


# ================================================================ S3 amp-stack rehearsal room: Rubin's rock-heavy beat, 2004 single
def scene3(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#1b1b1b'), (1, '#0a0a0a')])
    # amp stacks pulsing
    for k, x in enumerate((180, 760)):
        for r in range(3):
            fill_rrect(ctx, x, 420 + r * 190, 140, 180, 8, '#222')
            rrect(ctx, x + 10, 430 + r * 190, 120, 160, 6)
            ctx.set_line_width(2)
            col(ctx, '#444')
            ctx.stroke()
            pr = 40 + 6 * abs(math.sin(t * 9 + r + k))
            fill_ellipse(ctx, x + 70, 510 + r * 190, pr, pr, '#111')
    # guitar riff wave
    for i in range(40):
        x = 340 + i * 10
        y = 640 + math.sin(i * 0.7 + t * 12) * 30 * abs(math.sin(t * 3))
        fill_ellipse(ctx, x, y, 4, 4, THEME['gold'])
    chip(ctx, 'THE BLACK ALBUM', 540, 470, t, 0.3, size=28)
    if t > 4.0:
        chip(ctx, '2004 SINGLE', 540, 780, t, 4.0, bg=THEME['red'], fg='#fff', size=30)
    rect(ctx, 0, 1220, W, H - 1220, '#2b2b2b')
    draw_person(ctx, RUBIN, O_RUBIN, 330, 1540, 560, 'r', t, 'point', 'happy', phase=0.2)
    draw_person(ctx, JAY, O_JAY_04, 740, 1540, 600, 'l', t, 'mic' if t > 2 else 'stand', 'talk' if t > 2 else 'happy', talk=t > 2, phase=0.5)


# ================================================================ S4 New Jersey roadside at night: the traffic stop + police dog
def scene4(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1100, [(0, '#03045e'), (1, '#023e8a')])
    for k in range(30):
        fill_ellipse(ctx, 180 + (k * 97) % 720, 400 + (k * 53) % 400, 2, 2, '#ffffff', 0.6)
    # trees + highway
    for x in range(160, 940, 90):
        poly(ctx, [(x, 1100), (x + 45, 960 - (x % 3) * 20), (x + 90, 1100)], '#081c15')
    rect(ctx, 0, 1100, W, H - 1100, '#343a40')
    for k in range(6):
        rect(ctx, ((k * 200 - t * 60) % 1200) - 100, 1440, 110, 10, '#f8f9fa')
    chip(ctx, 'NEW JERSEY • 1990s', 540, 440, t, 0.2, size=28)
    on = int(t * 4) % 2
    # stopped car with Jay-Z inside
    occ = [(JAY, O_JAY_94, 0.05, 'l', 'serious', 0.0, 'stand')]
    draw_car(ctx, 380, 1330, 560, '#3a3a3a', facing=-1, t=t, kind='sedan', speed=0, occupants=occ, window_tint=0.1)
    # police cruiser behind with lights
    draw_car(ctx, 900, 1330, 420, '#f8f9fa', facing=-1, t=t, kind='police', speed=0)
    radial_glow(ctx, 900, 1170, 200, '#e63946' if on else '#1d4ed8', 0.45)
    officer = Person('#e0ac8a', 'short', '#4a2f1c', build=1.2)
    draw_person(ctx, officer, O_(shirt='#1d3557', pants='#1d3557', shoes='#111', hat=('cap', '#1d3557'), tag='OFFICER'),
                700, 1500, 520, 'l', t, 'idle_talk' if t < 6.5 else 'phone', 'serious', talk=t < 6.5, phase=0.3)
    if t > 7.0:
        p = clamp((t - 7.0) / 2.5)
        handler = Person('#8d5524', 'short', '#120c08', build=1.1)
        hx_ = lerp(960, 800, p)
        draw_person(ctx, handler, O_(shirt='#1d3557', pants='#1d3557', shoes='#111', hat=('cap', '#1d3557'), tag='K-9 UNIT'),
                    hx_, 1600, 500, 'l', t, 'walk' if p < 1 else 'stand', 'serious', phase=0.6)
        dog(ctx, hx_ - 150, 1600, 0.9, t, facing=-1)
    if t > 10.4:
        chip(ctx, 'THE "PROBLEM" = A POLICE DOG', 540, 700, t, 10.4, bg=THEME['gold'], fg='#111', size=26)


# ================================================================ S5 2010 talk: Jay-Z and Cornel West on stage
def scene5(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#2b2d42'), (1, '#0d0d0d')])
    # lecture-hall stage with two armchairs and a backdrop
    fill_rrect(ctx, 200, 400, 680, 300, 10, '#14213d')
    text(ctx, 'LIVE CONVERSATION', 540, 470, 36, '#fca311')
    text(ctx, '2010', 540, 530, 34, '#ffffff')
    if t < 3.3:
        chip(ctx, 'LAST VERSE: "A COWARD"', 540, 620, t, 0.2, size=26)
    else:
        chip(ctx, 'IT\'S A DOUBLE MEANING', 540, 620, t, 3.3, bg=THEME['gold'], fg='#111', size=26)
    rect(ctx, 160, 1150, 760, 50, '#3a3a3a')
    for x in (330, 750):
        fill_rrect(ctx, x - 80, 1040, 160, 110, 20, '#6b2c1f')
    draw_person(ctx, JAY, O_JAY_SUIT, 330, 1150, 440, 'r', t, 'idle_talk', 'talk', talk=t > 3.3, phase=0.1)
    draw_person(ctx, WEST, O_WEST, 750, 1150, 440, 'l', t, 'idle_talk', 'happy', talk=t <= 3.3, phase=0.5)
    rng = random.Random(33)
    for row in range(2):
        for i in range(6):
            P, O = crowd_person(rng)
            draw_person(ctx, P, O, 200 + i * 140 + row * 70, 1720 + row * 150, 480, 'back', t, 'clap' if (i + row) % 3 == 0 else 'stand',
                        'happy', phase=i + row, upper_only=True)


# ================================================================ S6 press room with camera flashes: the Grammy
def scene6(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3d2b1f'), (1, '#120c08')])
    # step-and-repeat wall (generic stars pattern)
    rect(ctx, 160, 380, 760, 820, '#f1faee')
    for r in range(8):
        for c in range(6):
            star(ctx, 220 + c * 128 + (r % 2) * 64, 430 + r * 100, 22, 9, 5, 0, THEME['gold'])
    text(ctx, 'BEST RAP SOLO PERFORMANCE', 540, 545, 30, '#111')
    draw_person(ctx, JAY, O_JAY_SUIT, 540, 1450, 600, 'front', t, 'cheer_one', 'happy', phase=0.2)
    # generic gold trophy in the raised hand area
    tx, ty = 600, 1450 - 600 * 1.02
    fill_rrect(ctx, tx - 14, ty, 28, 60, 6, '#d4af37')
    fill_ellipse(ctx, tx, ty - 6, 30, 18, '#ffd166')
    rect(ctx, 0, 1300, W, H - 1300, '#2b2b2b')
    rng = random.Random(41)
    for k, x in enumerate((220, 400, 680, 860)):
        P, O = crowd_person(rng)
        draw_person(ctx, P, O, x, 1760, 460, 'back', t, 'phone', 'happy', phase=k, upper_only=True)
        if int(t * 5 + k * 3) % 4 == 0:
            radial_glow(ctx, x + 30, 1360, 120, '#ffffff', 0.7)
    chip(ctx, 'GRAMMY WIN', 540, 470, t, 0.3, bg=THEME['red'], fg='#fff', size=32)


# ================================================================ S7 outro: empty night highway + exit sign (no humans)
def scene7(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#03045e'), (1, '#000814')])
    poly(ctx, [(380, 1100), (700, 1100), (1000, 1830), (80, 1830)], '#343a40')
    for k in range(6):
        f = ((t * 0.5 + k / 6) % 1)
        y = lerp(1110, 1820, f * f)
        w = lerp(6, 40, f)
        rect(ctx, 540 - w / 2, y, w, lerp(10, 60, f), '#f8f9fa')
    fill_rrect(ctx, 600, 1000, 300, 110, 10, '#2d6a4f')
    text(ctx, 'NEXT EXIT', 750, 1035, 26, '#fff')
    text(ctx, 'MORE STORIES', 750, 1075, 26, '#fff')
    line(ctx, 750, 1110, 750, 1200, 8, '#888')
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
    dict(name='01_hook', title='WRONG HOOK?', start=0.0, end=8.85, fn=scene1, trivia=True),
    dict(name='02_the_idea', title='THE IDEA', start=8.85, end=16.35, fn=scene2),
    dict(name='03_the_beat', title='THE BEAT', start=16.35, end=24.55, fn=scene3),
    dict(name='04_the_stop', title='THE STOP', start=24.55, end=38.4, fn=scene4),
    dict(name='05_double_meaning', title='DOUBLE MEANING', start=38.4, end=47.0, fn=scene5),
    dict(name='06_the_grammy', title='THE GRAMMY', start=47.0, end=51.2, fn=scene6),
    dict(name='07_stay_tuned', title='STAY TUNED', start=51.2, end=55.7, fn=scene7),
]
