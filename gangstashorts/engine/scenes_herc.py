"""Scenes for: Myth busted - Kool Herc invented rapping (he was the DJ; Coke La Rock is usually credited on the mic)."""
from batch2_common import *

PREFIX = 'gangstashorts_kool_herc'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#ffbe0b', red='#fb5607', black='#1a0f08')

HERC = Person('#4f2c1d', 'afro', '#0d0907', facial='mustache', build=1.3)
COKE = Person('#5a3424', 'afro', '#0d0907', facial='goatee', build=1.0)
CINDY = Person('#6b3e26', 'afro', '#120c08', female=True, lashes=True, earrings='hoop_gold', build=1.05)
O_HERC = O_(shirt='#f1faee', jacket='#6a4c93', pants='#3d2b1f', shoes='#111', chain='gold', pendant='KOOL HERC', collar=True,
            tex={'jacket': 'satin'})
O_COKE = O_(shirt='#f4a261', pants='#3d5a80', shoes='#fff', tag='COKE LA ROCK', collar=True, hat=('kangol', '#264653'),
            tex={'pants': 'denim'})
O_CINDY = O_(shirt='#ff006e', dress='#ff006e', pants='#ff006e', shoes='#fff', tag='CINDY CAMPBELL', tex={'dress': 'satin'})


def rec_room(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#3d2b1f'), (1, '#1a0f08')])
    for k in range(9):
        rect(ctx, 160 + k * 86, 380, 80, 760, '#6c584c' if k % 2 else '#5a4a3f')
    for k in range(8):
        radial_glow(ctx, 210 + k * 95, 420, 60, ['#ff006e', '#ffbe0b', '#3a86ff', '#8338ec'][k % 4], 0.35 + 0.25 * abs(math.sin(t * 3 + k)))
    rect(ctx, 0, 1140, W, H - 1140, '#7f5539')


# S1 hook: a hip hop history wall poster being corrected
def scene1(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#ffbe0b'), (1, '#fb5607')])
    fill_rrect(ctx, 220, 400, 640, 520, 12, '#1a0f08')
    text(ctx, 'WHO RAPPED FIRST?', 540, 470, 40, THEME['gold'])
    turntables(ctx, 540, 600, t, 360)
    if t > 2.0:
        chip(ctx, 'HERC = THE DJ', 540, 800, t, 2.0, bg=THEME['red'], fg='#fff', size=30)
    rect(ctx, 0, 1150, W, H - 1150, '#3d2b1f')
    P = Person('#c68642', 'curly', '#1a120c', female=True, lashes=True, earrings='hoop_gold')
    draw_person(ctx, P, O_(shirt='#3a86ff', pants='#1d3557', shoes='#fff', tag='GUIDE', collar=True), 540, 1560, 560, 'front', t,
                'point', 'happy', talk=True, phase=0.2)


# S2 1520 Sedgwick Avenue, 1973: building exterior at dusk -> rec room
def scene2(ctx, t, tg):
    if t < 6.0:
        vgrad(ctx, 0, 0, W, 1200, [(0, '#ff9e00'), (1, '#9d0208')])
        rect(ctx, 200, 400, 680, 800, '#9c6644')
        for r in range(7):
            for c in range(5):
                fill_rrect(ctx, 230 + c * 128, 430 + r * 108, 80, 80, 4, '#ffd166' if (r + c + int(t * 2)) % 5 == 0 else '#3d2b1f')
        fill_rrect(ctx, 470, 1060, 140, 140, 6, '#2b1d14')
        fill_rrect(ctx, 400, 1000, 280, 50, 6, '#1d3557')
        text(ctx, '1520 SEDGWICK AVE', 540, 1025, 24, '#fff')
        rect(ctx, 0, 1200, W, H - 1200, '#6c757d')
        chip(ctx, 'AUG 11, 1973 • THE BRONX', 540, 460, t, 0.2, size=28)
        rng = random.Random(4)
        for k, x in enumerate((280, 460, 640, 820)):
            Pp, O = crowd_person(rng)
            O['fit'] = 'regular'
            draw_person(ctx, Pp, O, x, 1700, 460, 'back', t, 'walk', 'happy', phase=k, upper_only=True)
    else:
        rec_room(ctx, t)
        chip(ctx, 'BACK-TO-SCHOOL PARTY', 540, 470, t, 6.0, size=28)
        draw_person(ctx, CINDY, O_CINDY, 320, 1450, 520, 'r', t, 'dance', 'happy', phase=0.2)
        turntables(ctx, 720, 1060, t, 300)
        draw_person(ctx, HERC, O_HERC, 720, 1460, 580, 'front', t, 'clap', 'happy', phase=0.5)


# S3 the breakbeat idea: two copies of the same record, speaker stacks
def scene3(ctx, t, tg):
    rec_room(ctx, t)
    speaker_stack(ctx, 230, 1140, t, 560)
    speaker_stack(ctx, 850, 1140, t, 560)
    turntables(ctx, 540, 1000, t, 380)
    text(ctx, 'COPY 1', 437, 980, 20, '#fff')
    text(ctx, 'COPY 2', 643, 980, 20, '#fff')
    draw_person(ctx, HERC, O_HERC, 540, 1440, 560, 'front', t, 'point' if int(t) % 2 else 'clap', 'cheer', phase=0.3)
    if t > 1.5:
        chip(ctx, 'TWO COPIES • ONE BREAK', 540, 470, t, 1.5, bg=THEME['gold'], fg='#111', size=28)
    if t > 6.0:
        k = int((t - 6.0) * 3) % 2
        chip(ctx, '◀ BREAK ▶' if k else '▶ BREAK ◀', 540, 560, t, 6.0, bg=THEME['red'], fg='#fff', size=26)
    crowd_backs(ctx, t, 31, acts=('dance', 'cheer'), fit='regular')


# S4 b-boys and b-girls on the floor
def scene4(ctx, t, tg):
    rec_room(ctx, t)
    chip(ctx, 'B-BOYS & B-GIRLS', 540, 470, t, 0.2, bg=THEME['gold'], fg='#111', size=32)
    rng = random.Random(41)
    for k, (x, fem) in enumerate(((320, False), (540, True), (760, False))):
        Pp = Person(rng.choice(['#4f2c1d', '#6b3e26', '#8d5524', '#c68642']), 'afro' if not fem else 'curly', '#120c08', female=fem,
                    lashes=fem)
        O = O_(shirt=rng.choice(['#3a86ff', '#ff006e', '#8338ec', '#ffbe0b']), pants='#1d3557', shoes='#fff', fit='regular')
        draw_person(ctx, Pp, O, x, 1500 + 20 * math.sin(t * 6 + k), 520, 'front', t, 'dance', 'cheer', phase=k * 0.7,
                    rot=0.1 * math.sin(t * 5 + k))


# S5 Coke La Rock on the mic next to Herc
def scene5(ctx, t, tg):
    rec_room(ctx, t)
    turntables(ctx, 360, 1060, t, 300)
    draw_person(ctx, HERC, O_HERC, 360, 1460, 560, 'r', t, 'clap', 'happy', phase=0.2)
    draw_person(ctx, COKE, O_COKE, 740, 1460, 560, 'l', t, 'mic', 'talk', talk=True, phase=0.5)
    if t > 1.5:
        chip(ctx, 'THE RHYMES', 740, 470, t, 1.5, bg=THEME['red'], fg='#fff', size=28)
    if t > 7.8:
        chip(ctx, '"HIP HOP\'S FIRST MC"', 540, 560, t, 7.8, bg=THEME['gold'], fg='#111', size=28)
    crowd_backs(ctx, t, 51, y0=1760, rows=1, acts=('hands_up', 'cheer'), fit='regular')


# S6 verdict: the beat + the voice
def scene6(ctx, t, tg):
    vgrad(ctx, 0, 0, 540, H, [(0, '#3a86ff'), (1, '#1a0f08')])
    ctx.save()
    ctx.rectangle(540, 0, 540, H)
    ctx.clip()
    vgrad(ctx, 540, 0, 540, H, [(0, '#ff006e'), (1, '#1a0f08')])
    ctx.restore()
    chip(ctx, 'THE BEAT', 330, 470, t, 0.2, size=28)
    chip(ctx, 'THE VOICE', 750, 470, t, 0.8, size=28)
    turntables(ctx, 330, 1060, t, 280)
    draw_person(ctx, HERC, O_HERC, 330, 1480, 540, 'front', t, 'clap', 'happy', phase=0.2)
    draw_person(ctx, COKE, O_COKE, 750, 1480, 540, 'front', t, 'mic', 'cheer', talk=True, phase=0.5)


# S7 outro: Bronx street sign at night (no humans)
def scene7(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#1a0f08'), (1, '#3d2b1f')])
    line(ctx, 540, 1000, 540, 1830, 14, '#6c757d')
    fill_rrect(ctx, 340, 1000, 400, 80, 8, '#2d6a4f')
    text(ctx, 'SEDGWICK AV', 540, 1040, 40, '#fff')
    fill_rrect(ctx, 360, 1100, 360, 70, 8, '#2d6a4f')
    text(ctx, 'HIP HOP BLVD', 540, 1135, 32, '#fff')
    radial_glow(ctx, 540, 960, 220, THEME['gold'], 0.25 + 0.1 * math.sin(t * 2))
    outro_lines(ctx, t, THEME['gold'], THEME['red'])


SLIDES = [
    dict(name='01_hook', title='THE MYTH', start=0.0, end=4.0, fn=scene1, trivia=True),
    dict(name='02_sedgwick_1973', title='THE BRONX, 1973', start=4.0, end=17.2, fn=scene2),
    dict(name='03_the_break', title='THE BIG IDEA', start=17.2, end=32.0, fn=scene3),
    dict(name='04_b_boys', title='B-BOYS', start=32.0, end=35.8, fn=scene4),
    dict(name='05_coke_la_rock', title='THE MIC', start=35.8, end=46.65, fn=scene5),
    dict(name='06_beat_and_voice', title='THE TRUTH', start=46.65, end=51.95, fn=scene6),
    dict(name='07_stay_tuned', title='STAY TUNED', start=51.95, end=56.2, fn=scene7),
]
