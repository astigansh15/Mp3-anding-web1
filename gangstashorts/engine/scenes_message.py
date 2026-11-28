"""Scenes for: Myth busted - Grandmaster Flash raps on "The Message" (he isn't on it)."""
from batch2_common import *

PREFIX = 'gangstashorts_the_message'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#f4d35e', red='#ee6352', black='#0d0d0d')

FLASH = Person('#5a3424', 'afro', '#0d0907', facial='mustache', build=1.0)
MEL = Person('#4f2c1d', 'short', '#0d0907', facial='mustache', build=1.35)
BOOTEE = Person('#6b3e26', 'short', '#0d0907', facial='beard', build=1.15)
SYLVIA = Person('#7a4a2e', 'curly', '#1a120c', female=True, lashes=True, earrings='hoop_gold', build=1.15, age=1)
O_FLASH = O_(shirt='#ee6352', pants='#1d1d1d', shoes='#fff', chain='gold', pendant='GRANDMASTER FLASH', hat=('kangol', '#111'),
             collar=True)
O_MEL = O_(shirt='#111111', jacket='#111111', pants='#111111', shoes='#111', tag='MELLE MEL', tex={'jacket': 'leather'})
O_BOOTEE = O_(shirt='#f4d35e', pants='#3d2b1f', shoes='#111', tag='DUKE BOOTEE', collar=True)
O_SYLVIA = O_(shirt='#6a0dad', dress='#6a0dad', pants='#6a0dad', shoes='#111', tag='SYLVIA ROBINSON', heels=True, chain='gold',
              tex={'dress': 'satin'})


# S1 laundromat: a fan reads the single's label
def scene1(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#caf0f8'), (1, '#90e0ef')])
    for k in range(4):
        x = 230 + k * 160
        fill_rrect(ctx, x - 70, 760, 140, 190, 10, '#f8f9fa')
        ctx.save()
        ctx.translate(x, 860)
        ctx.rotate(t * 5 + k)
        fill_ellipse(ctx, 0, 0, 48, 48, '#48cae4')
        rect(ctx, -30, -4, 60, 8, '#ffffff', 0.7)
        ctx.restore()
    rect(ctx, 0, 1150, W, H - 1150, '#adb5bd')
    vinyl45(ctx, 540, 540, 120, t * 0.4, label=THEME['gold'], txt='')
    fill_rrect(ctx, 300, 700, 480, 90, 10, '#fff8e1')
    text(ctx, 'GRANDMASTER FLASH', 540, 730, 30, '#111')
    text(ctx, '& THE FURIOUS FIVE', 540, 765, 24, '#111')
    if t > 4.5:
        chip(ctx, 'FLASH ISN\'T ON IT', 540, 840, t, 4.5, bg=THEME['red'], fg='#fff', size=30)
    P = Person('#8d5524', 'afro', '#120c08')
    draw_person(ctx, P, O_(shirt='#ffbe0b', pants='#3d5a80', shoes='#fff', collar=True), 540, 1560, 560, 'front', t,
                'phone' if t < 4.5 else 'shrug', 'happy' if t < 4.5 else 'shock', phase=0.2)


# S2 Sylvia Robinson's office with a wall of gold records
def scene2(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3d2b1f'), (1, '#1a0f08')])
    for r in range(2):
        for c in range(3):
            x, y = 250 + c * 290, 420 + r * 230
            fill_rrect(ctx, x - 90, y, 180, 200, 8, '#5a3a22')
            fill_ellipse(ctx, x, y + 90, 70, 70, '#d4af37')
            fill_ellipse(ctx, x, y + 90, 20, 20, '#5a3a22')
    chip(ctx, 'SUGAR HILL • 1982', 540, 400, t, 0.2, size=28)
    fill_rrect(ctx, 200, 1180, 680, 70, 10, '#6b4428')
    draw_person(ctx, SYLVIA, O_SYLVIA, 540, 1500, 580, 'front', t, 'idle_talk', 'serious', talk=True, phase=0.3)
    if t > 4.0:
        chip(ctx, 'A SONG ABOUT REAL LIFE', 540, 900, t, 4.0, bg=THEME['gold'], fg='#111', size=28)


# S3 mixing-console room: Duke Bootee + Melle Mel trade verses
def scene3(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#1b263b'), (1, '#0d0d0d')])
    fill_rrect(ctx, 180, 400, 720, 360, 14, '#415a77', 0.5)
    rrect(ctx, 180, 400, 720, 360, 14)
    ctx.set_line_width(6)
    col(ctx, '#adb5bd')
    ctx.stroke()
    fill_rrect(ctx, 160, 1150, 760, 110, 10, '#2b2d42')
    for k in range(24):
        h_ = 20 + 30 * abs(math.sin(t * 4 + k * 0.6))
        rect(ctx, 180 + k * 31, 1170 + 60 - h_, 14, h_, '#06d6a0' if k % 3 else '#ffd166')
    turn = int(t * 0.8) % 2
    draw_person(ctx, BOOTEE, O_BOOTEE, 360, 1100, 420, 'r', t, 'mic', 'talk' if turn == 0 else 'happy', talk=turn == 0, phase=0.2)
    draw_person(ctx, MEL, O_MEL, 720, 1100, 440, 'l', t, 'mic', 'talk' if turn == 1 else 'happy', talk=turn == 1, phase=0.6)
    if t > 6.8:
        chip(ctx, 'RELEASED JULY 1982', 540, 870, t, 6.8, bg=THEME['red'], fg='#fff', size=28)
    rect(ctx, 0, 1260, W, H - 1260, '#1a1a1a')


# S4 block party: Flash at the turntables, frowning at the poster
def scene4(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1200, [(0, '#ffafcc'), (1, '#cdb4db')])
    rect(ctx, 160, 420, 760, 780, '#a26769')
    for r in range(6):
        for c in range(9):
            fill_rrect(ctx, 168 + c * 84, 430 + r * 70, 76, 62, 3, '#b5838d' if (r + c) % 2 else '#9a6b70')
    fill_rrect(ctx, 600, 470, 280, 360, 6, '#f8f9fa')
    text(ctx, '"THE MESSAGE"', 740, 520, 28, '#111')
    text(ctx, 'GRANDMASTER FLASH', 740, 580, 20, THEME['red'])
    text(ctx, '& THE FURIOUS FIVE', 740, 610, 18, '#111')
    text(ctx, 'ON THE RECORD:', 740, 680, 18, '#111')
    text(ctx, 'MELLE MEL', 740, 720, 22, '#111')
    text(ctx, 'DUKE BOOTEE', 740, 760, 22, '#111')
    rect(ctx, 0, 1200, W, H - 1200, '#6c757d')
    turntables(ctx, 360, 1060, t, 300)
    draw_person(ctx, FLASH, O_FLASH, 360, 1480, 560, 'r', t, 'point' if t > 2 else 'clap', 'angry' if t > 4.5 else 'serious',
                phase=0.2)
    if t > 1.0:
        chip(ctx, 'NOT ON THE RECORDING', 540, 900, t, 1.0, bg=THEME['red'], fg='#fff', size=26)


# S5 1982 subway platform: people listening on a boombox -> the honors
def scene5(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#e9ecef'), (1, '#adb5bd')])
    for k in range(10):
        rect(ctx, 160 + k * 76, 400, 70, 600, '#f8f9fa' if k % 2 else '#dee2e6')
    fill_rrect(ctx, 260, 440, 560, 80, 8, '#111')
    text(ctx, 'UPTOWN • 1982', 540, 480, 30, '#fff')
    rect(ctx, 0, 1000, W, 30, '#ffd166')
    rect(ctx, 0, 1030, W, H - 1030, '#6c757d')
    fill_rrect(ctx, 460, 1180, 160, 90, 12, '#222')
    for cx_ in (500, 580):
        r = 24 + 3 * abs(math.sin(t * 8))
        fill_ellipse(ctx, cx_, 1225, r, r, '#555')
    rng = random.Random(61)
    for k, (x, fc) in enumerate(((260, 'r'), (820, 'l'))):
        Pp, O = crowd_person(rng)
        O['fit'] = 'regular'
        draw_person(ctx, Pp, O, x, 1540, 540, fc, t, 'stand' if k else 'dance', 'serious', phase=k)
    if t < 4.9:
        chip(ctx, 'PARTY RHYMES → REAL LIFE', 540, 640, t, 0.3, bg=THEME['gold'], fg='#111', size=28)
    elif t < 12.8:
        chip(ctx, '2002 • NATIONAL RECORDING REGISTRY', 540, 640, t, 4.9, bg=THEME['red'], fg='#fff', size=24)
        chip(ctx, 'FIRST HIP HOP RECORDING', 540, 720, t, 5.4, size=26)
    else:
        chip(ctx, 'ONE OF THE GREATEST SONGS EVER', 540, 640, t, 12.8, bg=THEME['gold'], fg='#111', size=24)


# S6 outro: a glowing envelope over a dusk skyline (no humans)
def scene6(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#22223b'), (1, '#4a4e69')])
    for k in range(8):
        hh = 260 + (k * 71) % 300
        rect(ctx, 160 + k * 96, 1830 - hh, 86, hh, '#22223b')
    ctx.save()
    ctx.translate(540, 1120 + 10 * math.sin(t * 2))
    fill_rrect(ctx, -170, -110, 340, 220, 10, '#f8f9fa')
    poly(ctx, [(-170, -110), (0, 20), (170, -110)], '#dee2e6')
    radial_glow(ctx, 0, 0, 240, THEME['gold'], 0.3)
    ctx.restore()
    outro_lines(ctx, t, THEME['gold'], THEME['red'])


SLIDES = [
    dict(name='01_hook', title='READ THE LABEL', start=0.0, end=7.55, fn=scene1, trivia=True),
    dict(name='02_sugar_hill', title='SUGAR HILL', start=7.55, end=17.35, fn=scene2),
    dict(name='03_the_session', title='THE SESSION', start=17.35, end=27.65, fn=scene3),
    dict(name='04_where_is_flash', title='WHERE\'S FLASH?', start=27.65, end=35.8, fn=scene4),
    dict(name='05_the_legacy', title='THE LEGACY', start=35.8, end=52.8, fn=scene5),
    dict(name='06_stay_tuned', title='STAY TUNED', start=52.8, end=57.2, fn=scene6),
]
