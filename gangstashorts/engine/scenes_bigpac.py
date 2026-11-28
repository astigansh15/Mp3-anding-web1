"""Scenes for: Myth busted - Tupac and Biggie were always enemies (they started as friends)."""
import random
from engine import *
from scenes_missy import chip, panel, O_

PREFIX = 'gangstashorts_biggie_tupac'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#f2c14e', red='#c1121f', black='#120c08')

TUPAC = Person('#8a5a3b', 'bald', facial='goatee', lashes=True, earrings='hoop_gold', brow=1.25, eye='#2e1a0f')
BIGGIE = Person('#3b2219', 'buzz', '#0d0907', facial='mustache', build=1.95)
KANE = Person('#4f2c1d', 'fade', '#0d0907', facial='mustache', build=1.05)

O_TUPAC_93 = O_(shirt='#f5f5f5', pants='#2f4a72', shoes='#ffffff', chain='gold', pendant='TUPAC', fit='baggy',
                hat=('bandana_front', '#1d3557'), tex={'pants': 'denim', 'hat': 'paisley'})
O_TUPAC_STAGE = O_(shirt='#111111', jacket='#3d2b1f', pants='#1d1d1d', shoes='#111', chain='gold', pendant='TUPAC', fit='baggy',
                   tex={'jacket': 'leather'})
O_BIGGIE = O_(shirt='#c1121f', pants='#1d1d1d', shoes='#111', chain='gold', pendant='BIGGIE', sleeves='long',
              hat=('kangol', '#1d1d1d'), fit='baggy', tex={'shirt': 'wool'})
O_BIGGIE_HOME = O_(shirt='#2a9d8f', pants='#1d3557', shoes='#fff', tag='BIGGIE', sleeves='long', fit='baggy',
                   tex={'pants': 'denim'})
O_KANE = O_(shirt='#f2c14e', jacket='#111', pants='#111', shoes='#111', chain='gold', pendant='BIG DADDY KANE',
            tex={'jacket': 'leather'})


def spot(ctx, x, y, w, t, c='#fff3c4', a=0.18):
    ctx.move_to(x, 230)
    ctx.line_to(x - w, y)
    ctx.line_to(x + w, y)
    ctx.close_path()
    col(ctx, c, a + 0.04 * math.sin(t * 3 + x))
    ctx.fill()


# ================================================================ S1 Brooklyn stoop at dusk: friends first
def scene1(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1200, [(0, '#f4a261'), (1, '#e76f51')])
    # brownstone with stoop
    rect(ctx, 160, 380, 760, 900, '#7f4f24')
    for r in range(3):
        for c in range(3):
            fill_rrect(ctx, 220 + c * 230, 420 + r * 190, 140, 150, 6, '#ffd6a5' if (r + c + int(t)) % 4 else '#ffe8c2')
            rect(ctx, 220 + c * 230, 490 + r * 190, 140, 6, '#5a3a22')
    for k in range(7):
        rect(ctx, 300 + k * 18, 1000 + k * 40, 480 - k * 36, 40, '#5a3a22' if k % 2 else '#6b4428')
    rect(ctx, 0, 1280, W, H - 1280, '#6c757d')
    # the two friends on the stoop, laughing
    draw_person(ctx, TUPAC, O_TUPAC_93, 430, 1300, 520, 'r', t, 'idle_talk', 'happy', talk=True, phase=0.1)
    draw_person(ctx, BIGGIE, O_BIGGIE, 680, 1300, 560, 'l', t, 'clap', 'happy', phase=0.5)
    # kids skipping rope in the street (backs)
    rng = random.Random(3)
    for k, x in enumerate((240, 860)):
        P, O = crowd_person(rng)
        draw_person(ctx, P, O, x, 1640, 420, 'back', t, 'dance', 'happy', phase=k)
    chip(ctx, 'FRIENDS FIRST', 540, 1440, t, 3.5, bg=THEME['gold'], fg='#111', size=34)


# ================================================================ S2 LA backyard, 1993: the debut single + a bottle
def scene2(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1100, [(0, '#ff9e00'), (0.6, '#ff6d00'), (1, '#9d0208')])
    fill_ellipse(ctx, 540, 900, 130, 130, '#ffd166')
    for x in (230, 850):
        line(ctx, x, 1100, x + 20, 560, 14, '#5a3a22')
        for k in range(6):
            a = -PI / 2 + (k - 2.5) * 0.45 + 0.05 * math.sin(t + k)
            line(ctx, x + 20, 560, x + 20 + math.cos(a) * 150, 560 + math.sin(a) * 90 + 60, 10, '#2d6a4f')
    # pool + deck
    rect(ctx, 0, 1100, W, H - 1100, '#ddb892')
    fill_rrect(ctx, 160, 1150, 760, 140, 30, '#48cae4')
    for k in range(5):
        line(ctx, 200 + k * 150 + math.sin(t * 2 + k) * 20, 1210, 260 + k * 150 + math.sin(t * 2 + k) * 20, 1210, 4, '#ffffff', 0.6)
    chip(ctx, 'LOS ANGELES • 1993', 540, 440, t, 0.2, size=30)
    # boombox playing the debut single
    fill_rrect(ctx, 430, 1020, 220, 100, 14, '#222')
    for cx_ in (480, 600):
        r = 30 + 3 * abs(math.sin(t * 8))
        fill_ellipse(ctx, cx_, 1070, r, r, '#555')
        fill_ellipse(ctx, cx_, 1070, 10, 10, '#111')
    for k in range(3):
        f = (t * 0.8 + k / 3) % 1
        fill_ellipse(ctx, 540 + k * 30, 1000 - f * 220, 10, 8, THEME['gold'], 1 - f)
        line(ctx, 550 + k * 30, 1000 - f * 220, 550 + k * 30, 970 - f * 220, 3, THEME['gold'], 1 - f)
    if t > 1.0:
        chip(ctx, "BIGGIE'S DEBUT SINGLE", 540, 940, t, 1.0, size=26)
    hand = t > 8.0
    draw_person(ctx, TUPAC, O_TUPAC_93, 330, 1560, 560, 'r', t, 'point' if not hand else 'push', 'cheer', talk=True, phase=0.2)
    draw_person(ctx, BIGGIE, O_BIGGIE, 760, 1560, 590, 'l', t, 'dance' if not hand else 'stand', 'happy', phase=0.6)
    if hand:
        # plain unlabeled bottle passed between them (gift)
        p = clamp((t - 8.0) / 0.8)
        bx = lerp(440, 640, p)
        fill_rrect(ctx, bx - 18, 1230, 36, 80, 8, '#7f4f24')
        fill_rrect(ctx, bx - 8, 1200, 16, 34, 4, '#5a3a22')
        sparkle(ctx, bx + 24, 1220, 14, '#fff')


# ================================================================ S3 LA living room at night: crash on the couch + "manager?"
def scene3(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#1b263b'), (1, '#0d1b2a')])
    # window with LA night lights
    fill_rrect(ctx, 200, 400, 680, 360, 10, '#0b132b')
    rng = random.Random(5)
    for k in range(60):
        x, y = rng.uniform(210, 870), rng.uniform(560, 750)
        fill_ellipse(ctx, x, y, 3, 3, rng.choice(['#ffd166', '#ffffff', '#f4a261']), 0.5 + 0.5 * abs(math.sin(t * 2 + k)))
    rect(ctx, 535, 400, 10, 360, '#3a3a3a')
    # lamp + couch
    radial_glow(ctx, 230, 900, 220, '#ffd166', 0.35)
    line(ctx, 230, 900, 230, 1160, 6, '#999')
    poly(ctx, [(180, 900), (280, 900), (260, 840), (200, 840)], '#ffd166')
    fill_rrect(ctx, 520, 1040, 380, 160, 30, '#6b4428')
    fill_rrect(ctx, 520, 980, 380, 90, 30, '#7f5539')
    rect(ctx, 0, 1260, W, H - 1260, '#3d2b1f')
    draw_person(ctx, BIGGIE, O_BIGGIE_HOME, 710, 1330, 520, 'l', t, 'idle_talk' if t < 5 else 'shrug', 'happy' if t < 5 else 'worried',
                talk=t < 5.5, phase=0.3)
    draw_person(ctx, TUPAC, O_TUPAC_93, 330, 1500, 560, 'r', t, 'idle_talk', 'serious' if t > 6 else 'happy', talk=t > 6.5, phase=0.1)
    if 4.2 < t:
        chip(ctx, 'BE MY MANAGER?', 700, 700, t, 4.2, size=28)
    if t > 7.2:
        chip(ctx, '"STAY WITH PUFF"', 330, 860, t, 7.2, bg=THEME['gold'], fg='#111', size=28)
    chip(ctx, 'REPORTEDLY', 540, 400, t, 0.4, bg='#333', fg='#fff', size=24)


# ================================================================ S4 Madison Square Garden, Oct 1993: freestyle side by side
def scene4(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#03045e'), (1, '#000814')])
    for k, x in enumerate((300, 540, 780)):
        spot(ctx, x, 1150, 170, t)
    # stage
    rect(ctx, 120, 1150, 840, 60, '#2b2d42')
    poly(ctx, [(160, 1150), (920, 1150), (960, 1210), (120, 1210)], '#3a3d5c')
    text(ctx, 'MADISON SQUARE GARDEN', 540, 460, 34, '#ffffff', outline='#000', ow=4)
    text(ctx, 'OCTOBER 1993', 540, 510, 30, THEME['gold'], outline='#000', ow=4)
    draw_person(ctx, TUPAC, O_TUPAC_STAGE, 300, 1150, 440, 'front', t, 'mic', 'talk', talk=t < 4, phase=0.1)
    draw_person(ctx, KANE, O_KANE, 540, 1150, 470, 'front', t, 'point' if t < 2 else 'cheer_one', 'happy', phase=0.4)
    draw_person(ctx, BIGGIE, O_BIGGIE, 780, 1150, 470, 'front', t, 'mic', 'talk', talk=t >= 2.5, phase=0.7)
    # crowd from behind
    rng = random.Random(77)
    for row in range(2):
        for i in range(6):
            P, O = crowd_person(rng)
            O['fit'] = 'baggy'
            draw_person(ctx, P, O, 200 + i * 140 + row * 70, 1720 + row * 150, 500, 'back', t, 'cheer' if (i + row) % 2 else 'hands_up',
                        'happy', phase=i + row, upper_only=True)
    if t > 7.6:
        chip(ctx, 'THEY ALSO RECORDED "RUNNIN\'"', 540, 620, t, 7.6, bg=THEME['gold'], fg='#111', size=26)


# ================================================================ S5 Manhattan, Nov 1994: night street outside a studio (non-graphic)
def scene5(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#0b0c10'), (1, '#1f2833')])
    # buildings
    for k, (x, w, h) in enumerate(((160, 220, 780), (390, 300, 900), (700, 220, 700))):
        rect(ctx, x, 1200 - h, w, h, '#1b1f2a')
        for r in range(int(h // 90)):
            for c in range(int(w // 70)):
                fill_rrect(ctx, x + 18 + c * 70, 1200 - h + 30 + r * 90, 40, 50, 4, '#ffd166' if (r * 3 + c + k) % 4 == 0 else '#2b2f3a')
    fill_rrect(ctx, 470, 1040, 140, 160, 8, '#ffd166', 0.35)
    text(ctx, 'STUDIO', 540, 1020, 26, '#ffd166')
    rect(ctx, 0, 1200, W, H - 1200, '#22262e')
    for k in range(6):
        line(ctx, 160 + k * 140, 1300, 220 + k * 140, 1300, 6, '#c9c9c9', 0.4)
    # police lights wash (respectful, dim)
    on = int(t * 4) % 2
    radial_glow(ctx, 200, 1180, 260, '#e63946' if on else '#1d4ed8', 0.35)
    radial_glow(ctx, 880, 1180, 260, '#1d4ed8' if on else '#e63946', 0.35)
    rect(ctx, 0, 0, W, H, '#000000', 0.25)
    chip(ctx, 'NOVEMBER 1994 • MANHATTAN', 540, 440, t, 0.2, size=28)
    # officer + onlookers (backs) facing the building
    officer = Person('#c68642', 'short', '#2b1d14', build=1.15)
    draw_person(ctx, officer, O_(shirt='#1d3557', pants='#1d3557', shoes='#111', hat=('cap', '#1d3557'), tag='POLICE'),
                780, 1520, 540, 'l', t, 'stand', 'serious', phase=0.2)
    rng = random.Random(15)
    for k, x in enumerate((240, 420, 600)):
        P, O = crowd_person(rng)
        draw_person(ctx, P, O, x, 1720, 480, 'back', t, 'stand', 'worried', phase=k, upper_only=True)
    if t > 3.0:
        chip(ctx, 'TUPAC IS SHOT', 540, 600, t, 3.0, bg=THEME['red'], fg='#fff', size=30)
    if t > 6.0:
        chip(ctx, 'HE BLAMES BIGGIE\'S CAMP', 540, 680, t, 6.0, size=26)


# ================================================================ S6 split: back to back, a crack between them
def scene6(ctx, t, tg):
    vgrad(ctx, 0, 0, 540, H, [(0, '#3d0c11'), (1, '#120c08')])
    ctx.save()
    ctx.rectangle(540, 0, 540, H)
    ctx.clip()
    vgrad(ctx, 540, 0, 540, H, [(0, '#0b132b'), (1, '#120c08')])
    ctx.restore()
    # widening crack
    p = clamp(t / 2.5)
    pts = [(540, 380)]
    rng = random.Random(4)
    for k in range(1, 13):
        pts.append((540 + rng.uniform(-30, 30) * p, 380 + k * 95))
    for i in range(len(pts) - 1):
        line(ctx, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], 4 + 8 * p, '#000000')
        line(ctx, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], 2, THEME['gold'], 0.6)
    draw_person(ctx, TUPAC, O_TUPAC_STAGE, 330, 1500, 560, 'l', t, 'stand', 'serious', phase=0.1)
    draw_person(ctx, BIGGIE, O_BIGGIE, 770, 1500, 600, 'r', t, 'shrug' if t < 2.4 else 'stand', 'sad', phase=0.4)
    chip(ctx, 'BIGGIE DENIED IT', 770, 700, t, 0.3, size=26)
    if t > 1.9:
        chip(ctx, 'NEVER RECOVERED', 540, 470, t, 1.9, bg=THEME['red'], fg='#fff', size=30)


# ================================================================ S7 outro: two mics, one spotlight each (no humans)
def scene7(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#120c08'), (1, '#2b1d14')])
    for x in (360, 720):
        spot(ctx, x, 1500, 150, t, a=0.12)
        line(ctx, x, 1100, x, 1500, 8, '#9a9a9a')
        fill_ellipse(ctx, x, 1500, 70, 14, '#555')
        fill_rrect(ctx, x - 24, 1040, 48, 80, 20, '#333')
        for k in range(4):
            line(ctx, x - 20, 1050 + k * 16, x + 20, 1050 + k * 16, 2, '#777')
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
    dict(name='01_hook', title='BEFORE THE BEEF', start=0.0, end=6.4, fn=scene1, trivia=True),
    dict(name='02_los_angeles', title='LOS ANGELES', start=6.4, end=17.4, fn=scene2),
    dict(name='03_stay_with_puff', title='THE ADVICE', start=17.4, end=28.75, fn=scene3),
    dict(name='04_the_garden', title='SIDE BY SIDE', start=28.75, end=38.75, fn=scene4),
    dict(name='05_manhattan_1994', title='NOVEMBER 1994', start=38.75, end=47.4, fn=scene5),
    dict(name='06_the_split', title='THE SPLIT', start=47.4, end=51.25, fn=scene6),
    dict(name='07_stay_tuned', title='STAY TUNED', start=51.25, end=55.6, fn=scene7),
]
