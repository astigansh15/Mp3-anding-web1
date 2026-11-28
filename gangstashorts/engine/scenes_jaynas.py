"""Scenes for: Myth busted - Jay-Z and Nas are still beefing (they made peace in 2005)."""
from batch2_common import *

PREFIX = 'gangstashorts_jay_nas'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#e9c46a', red='#e63946', black='#0d1b2a')

JAY = Person('#5a3424', 'edgeup', '#0d0907', build=1.0)
NAS = Person('#6b3e26', 'fade', '#0d0907', facial='goatee', build=1.0)
O_JAY01 = O_(shirt='#1d3557', pants='#3d5a80', shoes='#fff', chain='silver', pendant='JAY-Z', hat=('cap', '#1d3557'), fit='baggy',
             jersey='4', tex={'pants': 'denim'})
O_NAS01 = O_(shirt='#f1faee', jacket='#3d2b1f', pants='#1d1d1d', shoes='#d4a373', chain='gold', pendant='NAS', fit='baggy',
             tex={'jacket': 'leather'})
O_JAY05 = O_(shirt='#111111', pants='#2b2d42', shoes='#fff', chain='silver', pendant='JAY-Z', hat=('cap', '#111'), fit='regular')
O_NAS05 = O_(shirt='#ffffff', jacket='#111111', pants='#111111', shoes='#111', chain='gold', pendant='NAS', fit='regular')


# S1 hook: city basketball court, two fan groups arguing
def scene1(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1150, [(0, '#8ecae6'), (1, '#ffb703')])
    for k in range(7):
        rect(ctx, 160 + k * 120, 600 - (k % 3) * 80, 100, 600, '#6c757d')
    rect(ctx, 0, 1150, W, H - 1150, '#c1440e')
    line(ctx, 160, 1350, 920, 1350, 6, '#fff')
    line(ctx, 540, 1150, 540, 1830, 6, '#fff')
    line(ctx, 830, 760, 830, 1150, 10, '#adb5bd')
    fill_rrect(ctx, 770, 740, 140, 90, 6, '#ffffff')
    rng = random.Random(3)
    for k, (x, fc, tag) in enumerate(((280, 'r', 'TEAM JAY'), (800, 'l', 'TEAM NAS'))):
        P, O = crowd_person(rng)
        O.update(tag=tag, fit='baggy')
        draw_person(ctx, P, O, x, 1560, 560, fc, t, 'point' if t < 4.5 else 'shrug', 'angry' if t < 4.5 else 'shock', talk=t < 4.5,
                    phase=k)
    if t > 4.6:
        chip(ctx, 'THE BEEF IS OVER', 540, 640, t, 4.6, bg=THEME['red'], fg='#fff', size=32)


# S2 Summer Jam 2001: stadium stage at sunset
def scene2(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#ff7b00'), (0.55, '#7b2cbf'), (1, '#10002b')])
    fill_rrect(ctx, 220, 400, 640, 120, 12, '#000', 0.8)
    text(ctx, 'SUMMER JAM 2001', 540, 460, 46, THEME['gold'])
    spots(ctx, (300, 540, 780), 1150, 160, t)
    rect(ctx, 140, 1150, 800, 50, '#240046')
    draw_person(ctx, JAY, O_JAY01, 540, 1150, 470, 'front', t, 'mic', 'angry', talk=True, phase=0.1)
    if t > 3.0:
        chip(ctx, 'FIRST SHOTS AT NAS', 540, 600, t, 3.0, bg=THEME['red'], fg='#fff', size=28)
    crowd_backs(ctx, t, 11, acts=('hands_up', 'cheer'))


# S3 street face-off: two cars blasting "Takeover" vs "Ether"
def scene3(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1060, [(0, '#0b132b'), (1, '#3a506b')])
    for k in range(6):
        rect(ctx, 160 + k * 130, 500 - (k % 2) * 60, 110, 700, '#1c2541')
        for r in range(6):
            fill_rrect(ctx, 175 + k * 130, 540 + r * 100 - (k % 2) * 60, 30, 40, 3, '#ffd166' if (r + k) % 3 == 0 else '#2b2f3a')
    rect(ctx, 0, 1060, W, H - 1060, '#343a40')
    draw_car(ctx, 330, 1190, 380, '#1d3557', facing=1, t=t, kind='sedan', speed=0)
    draw_car(ctx, 760, 1190, 380, '#9d0208', facing=-1, t=t, kind='sedan', speed=0)
    for k in range(4):
        f = (t * 0.9 + k / 4) % 1
        fill_ellipse(ctx, 330 + f * 120, 1020 - f * 200, 9, 7, '#8ecae6', 1 - f)
        fill_ellipse(ctx, 760 - f * 120, 1020 - f * 200, 9, 7, '#ffb703', 1 - f)
    chip(ctx, '"TAKEOVER"', 330, 840, t, 0.3, bg='#1d3557', fg='#fff', size=28)
    if t > 3.1:
        chip(ctx, '"ETHER"', 760, 840, t, 3.1, bg=THEME['red'], fg='#fff', size=28)
    rng = random.Random(8)
    for k, (x, tag) in enumerate(((250, 'TEAM JAY'), (420, 'TEAM JAY'), (660, 'TEAM NAS'), (830, 'TEAM NAS'))):
        P, O = crowd_person(rng)
        O['fit'] = 'baggy'
        draw_person(ctx, P, O, x, 1720, 460, 'back', t, 'cheer' if t > 7.5 else 'stand', 'happy', phase=k, upper_only=True)
    if t > 7.6:
        chip(ctx, 'FANS PICK SIDES', 540, 470, t, 7.6, size=28)


# S4 "I Declare War" 2005: arena, Jay brings out Nas
def scene4(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#03071e'), (1, '#370617')])
    fill_rrect(ctx, 200, 390, 680, 150, 12, '#000', 0.85)
    text(ctx, '"I DECLARE WAR"', 540, 450, 50, THEME['red'])
    text(ctx, 'NEW JERSEY • OCT 27, 2005', 540, 505, 26, '#fff')
    for k in range(10):
        f = ((t * 0.5 + k * 0.1) % 1)
        if t > 3.0:
            star(ctx, 200 + k * 75, 620 + 40 * math.sin(k + t), 18 * (1 - f) + 4, 6, 8, t, THEME['gold'], 1 - f)
    spots(ctx, (360, 720), 1150, 170, t)
    rect(ctx, 140, 1150, 800, 50, '#2b2d42')
    reveal = t > 3.5
    draw_person(ctx, JAY, O_JAY05, 360 if reveal else 540, 1150, 470, 'front' if not reveal else 'r', t,
                'mic' if not reveal else ('point' if t < 6 else 'cheer_one'), 'happy', talk=not reveal or t > 9, phase=0.2)
    if reveal:
        p = ease(clamp((t - 3.5) / 1.2))
        draw_person(ctx, NAS, O_NAS05, lerp(900, 720, p), 1150, 470, 'l', t, 'walk' if p < 1 else 'mic', 'happy', talk=p >= 1, phase=0.6)
    if t > 8.6:
        chip(ctx, 'THE BEEF IS DONE', 540, 620, t, 8.6, bg=THEME['gold'], fg='#111', size=30)
    crowd_backs(ctx, t, 21, acts=('hands_up', 'cheer', 'clap'))


# S5 rooftop at night 2006: label mates, "Black Republican"
def scene5(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#0d1b2a'), (1, '#1b263b')])
    for k in range(40):
        fill_ellipse(ctx, 170 + (k * 61) % 740, 380 + (k * 37) % 300, 2, 2, '#fff', 0.5 + 0.5 * abs(math.sin(t + k)))
    for k in range(8):
        hh = 260 + (k * 53) % 260
        rect(ctx, 160 + k * 96, 1150 - hh, 86, hh, '#415a77')
        for r in range(int(hh // 50)):
            fill_rrect(ctx, 172 + k * 96, 1150 - hh + 14 + r * 50, 24, 26, 3, '#ffd166' if (r + k) % 3 == 0 else '#2b3b55')
    rect(ctx, 0, 1150, W, H - 1150, '#3a3a3a')
    chip(ctx, 'DEF JAM • 2006', 540, 440, t, 0.2, size=30)
    shake = t > 1.5
    draw_person(ctx, JAY, O_JAY05, 370, 1500, 560, 'r', t, 'push' if shake else 'stand', 'happy', phase=0.2)
    draw_person(ctx, NAS, O_NAS05, 710, 1500, 560, 'l', t, 'push' if shake else 'stand', 'happy', phase=0.5)
    if t > 4.6:
        chip(ctx, '"BLACK REPUBLICAN"', 540, 640, t, 4.6, bg=THEME['gold'], fg='#111', size=28)
    if t > 9.8:
        chip(ctx, 'RIVALS → LABEL MATES', 540, 720, t, 9.8, bg=THEME['red'], fg='#fff', size=28)


# S6 outro: two kings on a chessboard (no humans)
def scene6(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#0d1b2a'), (1, '#000814')])
    for r in range(6):
        for c in range(8):
            poly(ctx, [(200 + c * 85 - (5 - r) * 6, 1150 + r * 70), (285 + c * 85 - (5 - r) * 6, 1150 + r * 70),
                       (285 + c * 85 - (5 - r) * 6 + 6, 1220 + r * 70), (200 + c * 85 - (5 - r) * 6 + 6, 1220 + r * 70)],
                 '#e9c46a' if (r + c) % 2 else '#1b263b')
    for x, colr in ((430, '#f1faee'), (650, '#111111')):
        poly(ctx, [(x - 50, 1260), (x + 50, 1260), (x + 30, 1100), (x - 30, 1100)], colr)
        fill_ellipse(ctx, x, 1090, 40, 22, colr)
        rect(ctx, x - 8, 1010, 16, 70, colr)
        rect(ctx, x - 26, 1030, 52, 14, colr)
        radial_glow(ctx, x, 1100, 120, THEME['gold'], 0.25)
    outro_lines(ctx, t, THEME['gold'], THEME['red'])


SLIDES = [
    dict(name='01_hook', title='PLOT TWIST', start=0.0, end=7.2, fn=scene1, trivia=True),
    dict(name='02_summer_jam', title='SUMMER JAM', start=7.2, end=13.75, fn=scene2),
    dict(name='03_takeover_ether', title='THE BEEF', start=13.75, end=24.1, fn=scene3),
    dict(name='04_i_declare_war', title='THE PEACE', start=24.1, end=41.4, fn=scene4),
    dict(name='05_label_mates', title='LABEL MATES', start=41.4, end=53.8, fn=scene5),
    dict(name='06_stay_tuned', title='STAY TUNED', start=53.8, end=57.9, fn=scene6),
]
