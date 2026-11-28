"""Scenes for: Myth busted - "Rapper's Delight" was not the first rap record (1979)."""
import random
from engine import *
from scenes_missy import chip, panel, O_

PREFIX = 'gangstashorts_first_rap'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (858, 300)
THEME.update(gold='#ffb703', red='#fb5607', black='#1a0f08')

# cast (approximate 1979 looks, no real likeness)
KINGTIM = Person('#5a3424', 'afro', '#120c08', facial='mustache', build=1.05)
SYLVIA = Person('#7a4a2e', 'curly', '#1a120c', female=True, lashes=True, earrings='hoop_gold', build=1.15, age=1)
MIKE = Person('#6b3e26', 'afro', '#120c08', build=0.95)
GEE = Person('#4f2c1d', 'afro', '#0d0907', build=0.95)
HANK = Person('#5a3424', 'short', '#0d0907', facial='mustache', build=1.35)
CAZ = Person('#4f2c1d', 'afro', '#0d0907', facial='goatee', build=1.0)
HOST = Person('#e0ac8a', 'short', '#4a2f1c', build=1.0)

O_TIM = O_(shirt='#f4a261', jacket='#6f1d1b', pants='#3d2b1f', shoes='#2b1b10', tag='KING TIM III', collar=True,
           tex={'jacket': 'leather'}, fit='regular')
O_SYLVIA = O_(shirt='#9d0208', dress='#9d0208', pants='#9d0208', shoes='#111', tag='SYLVIA ROBINSON', heels=True,
              chain='gold', tex={'dress': 'satin', 'shirt': 'satin'})
O_MIKE = O_(shirt='#e9c46a', jacket='#264653', pants='#e9d8a6', shoes='#fff', tag='WONDER MIKE', collar=True,
            tex={'jacket': 'satin'})
O_GEE = O_(shirt='#ffffff', jacket='#9b2226', pants='#1d3557', shoes='#fff', tag='MASTER GEE', collar=True,
           tex={'pants': 'denim'})
O_HANK = O_(shirt='#2a9d8f', jacket='#3d2b1f', pants='#2b2b2b', shoes='#111', tag='BIG BANK HANK', collar=True,
            hat=('kangol', '#c1121f'), tex={'jacket': 'leather'})
O_CAZ = O_(shirt='#e76f51', jacket='#1d3557', pants='#3a3a3a', shoes='#fff', tag='GRANDMASTER CAZ',
           hat=('kangol', '#111'), tex={'jacket': 'denim'})
O_HOST = O_(shirt='#ffffff', jacket='#6a0dad', pants='#2b2b2b', shoes='#111', tie='#ffb703', tag='HOST',
            tex={'jacket': 'satin'})


def bulbs(ctx, x, y, w, h, t, n=14):
    for k in range(n):
        f = k / (n - 1)
        for (bx, by) in ((x + f * w, y), (x + f * w, y + h)):
            on = (int(t * 6) + k) % 2
            fill_ellipse(ctx, bx, by, 9, 9, '#ffe066' if on else '#7a5c00')


def vinyl45(ctx, x, y, r, t, label='#fb5607', txt='B'):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(t * 4)
    fill_ellipse(ctx, 0, 0, r, r, '#111')
    for k in range(5):
        ctx.arc(0, 0, r * (0.5 + k * 0.1), 0, 2 * PI)
        ctx.set_line_width(1.5)
        col(ctx, '#333')
        ctx.stroke()
    fill_ellipse(ctx, 0, 0, r * 0.36, r * 0.36, label)
    fill_ellipse(ctx, 0, 0, r * 0.12, r * 0.12, '#eee')
    text(ctx, txt, 0, -r * 0.22, r * 0.16, '#111')
    ctx.restore()


# ================================================================ S1 game show: "first rap record?" -> WRONG
def game_show(ctx, t, verdict=False):
    vgrad(ctx, 0, 0, W, H, [(0, '#2b0a3d'), (1, '#120417')])
    for k in range(9):
        a = -PI / 2 + (k - 4) * 0.16 + 0.05 * math.sin(t * 1.5 + k)
        ctx.move_to(540, 1250)
        ctx.line_to(540 + math.cos(a - 0.03) * 1200, 1250 + math.sin(a - 0.03) * 1200)
        ctx.line_to(540 + math.cos(a + 0.03) * 1200, 1250 + math.sin(a + 0.03) * 1200)
        ctx.close_path()
        col(ctx, '#ffb703' if k % 2 else '#fb5607', 0.08)
        ctx.fill()
    # question board
    fill_rrect(ctx, 200, 400, 680, 300, 16, '#1a0f08')
    bulbs(ctx, 215, 412, 650, 276, t)
    # podiums
    fill_rrect(ctx, 600, 1050, 260, 170, 12, '#3a0ca3')
    fill_rrect(ctx, 220, 1080, 200, 140, 12, '#7209b7')
    rect(ctx, 160, 1220, 760, 40, '#2b2b2b')
    contestant = Person('#8d5524', 'curly', '#1a120c', female=True, lashes=True, build=1.1)
    o_c = O_(shirt='#2a9d8f', pants='#264653', shoes='#fff', tag='CONTESTANT', collar=True)
    return contestant, o_c


def scene1(ctx, t, tg):
    contestant, o_c = game_show(ctx, t)
    text(ctx, 'THE FIRST', 540, 480, 46, '#ffffff', outline='#000', ow=4)
    text(ctx, 'RAP RECORD?', 540, 545, 58, THEME['gold'], outline='#000', ow=5)
    ans = t > 2.9
    if ans:
        text(ctx, '"RAPPER\'S DELIGHT"', 540, 630, 36, '#ffffff', outline='#000', ow=4, a=clamp((t - 2.9) / 0.3))
    wrong = t > 5.3
    draw_person(ctx, HOST, O_HOST, 320, 1210, 520, 'r', t, 'point' if wrong else 'idle_talk', 'happy', talk=not wrong, phase=0.2)
    draw_person(ctx, contestant, o_c, 730, 1180, 500, 'l', t, 'shrug' if wrong else ('hands_up' if ans else 'stand'),
                'shock' if wrong else 'happy', phase=0.5)
    fill_ellipse(ctx, 680, 1050, 26, 12, '#e63946' if int(t * 8) % 2 or not ans else '#ff8fa3')
    if wrong:
        p = ease_out_back(clamp((t - 5.3) / 0.35))
        ctx.save()
        ctx.translate(540, 820)
        ctx.scale(p, p)
        for s in (1, -1):
            ctx.save()
            ctx.rotate(s * 0.78)
            fill_rrect(ctx, -110, -22, 220, 44, 10, '#e63946')
            ctx.restore()
        ctx.restore()
        chip(ctx, 'WRONG!', 540, 960, t, 5.4, bg='#e63946', fg='#fff', size=34)
    rng = random.Random(4)
    for i in range(6):
        P, O = crowd_person(rng)
        O['fit'] = 'regular'
        draw_person(ctx, P, O, 210 + i * 132, 1760, 470, 'back', t, 'clap' if i % 2 else 'cheer_one', 'happy',
                    phase=i * 0.3, upper_only=True)


# ================================================================ S2 1979 roller rink: Fatback + King Tim III
def scene2(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#1b0b2e'), (1, '#3a1d0b')])
    # mirror ball + dots
    radial_glow(ctx, 540, 420, 140, '#ffffff', 0.25)
    fill_ellipse(ctx, 540, 420, 50, 50, '#cfd3da')
    rng = random.Random(2)
    for k in range(60):
        a = rng.uniform(0, 2 * PI) + t * 0.6
        rr = rng.uniform(120, 520)
        fill_ellipse(ctx, 540 + math.cos(a) * rr, 640 + math.sin(a) * rr * 0.6, 5, 5, rng.choice(['#ffb703', '#fb5607', '#8ecae6', '#ffffff']), 0.7)
    # little stage with drum kit (FATBACK) behind King Tim
    rect(ctx, 200, 1000, 680, 30, '#5a3a22')
    fill_ellipse(ctx, 360, 930, 80, 80, '#f1faee')
    ctx.arc(360, 930, 80, 0, 2 * PI)
    ctx.set_line_width(8)
    col(ctx, '#9d0208')
    ctx.stroke()
    text(ctx, 'FATBACK', 360, 930, 26, '#9d0208')
    for cx_ in (270, 450):
        fill_ellipse(ctx, cx_, 830 + 4 * math.sin(t * 12 + cx_), 40, 8, '#e9c46a')
        line(ctx, cx_, 838, cx_, 990, 4, '#888')
    draw_person(ctx, KINGTIM, O_TIM, 640, 1010, 480, 'front', t, 'mic', 'talk', talk=True, phase=0.1)
    # rink floor + skaters gliding
    vgrad(ctx, 0, 1030, W, H - 1030, [(0, '#c97b3a'), (1, '#7a4319')])
    for k in range(6):
        line(ctx, 0, 1080 + k * 90, W, 1080 + k * 90, 2, '#5a2e10', 0.5)
    rng = random.Random(9)
    for k in range(4):
        P, O = crowd_person(rng)
        O['fit'] = 'regular'
        O['pants'] = rng.choice(['#e9d8a6', '#bc6c25', '#1d3557'])
        span = 900
        x = 160 + ((t * 120 + k * 230) % span) * 0.85
        draw_person(ctx, P, O, x, 1640 + (k % 2) * 40, 470, 'back', t, 'dance', 'happy', phase=k)


# ================================================================ S3 diner jukebox: the B-side
def scene3(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1250, [(0, '#e9f5f2'), (1, '#b7e4c7')])
    for r in range(6):
        for c in range(10):
            rect(ctx, c * 108, 1250 + r * 110, 108, 110, '#111' if (r + c) % 2 else '#f1faee')
    # jukebox
    jx, jy = 540, 520
    fill_rrect(ctx, jx - 200, jy, 400, 640, 180, '#9d0208')
    fill_rrect(ctx, jx - 170, jy + 40, 340, 300, 150, '#ffe066')
    radial_glow(ctx, jx, jy + 200, 220, '#ffb703', 0.5)
    vinyl45(ctx, jx, jy + 210, 110, t, txt='B-SIDE')
    for k in range(6):
        fill_rrect(ctx, jx - 150 + k * 52, jy + 400, 40, 160, 10, ['#e63946', '#ffb703', '#2a9d8f', '#8ecae6', '#ffb703', '#e63946'][k], 0.85)
    text(ctx, '"KING TIM III', 540, 460, 34, '#1a0f08')
    text(ctx, '(PERSONALITY JOCK)"', 540, 1210, 30, '#1a0f08')
    # customer choosing the song (side view facing jukebox)
    P = Person('#a0522d', 'afro', '#1a120c', build=1.0)
    draw_person(ctx, P, O_(shirt='#fefae0', pants='#bc6c25', shoes='#fff', collar=True, jacket='#606c38', tex={'jacket': 'wool'}),
                220, 1520, 560, 'r', t, 'point', 'happy', phase=0.3)
    P2 = Person('#f1c27d', 'long', '#6f4e37', female=True, lashes=True)
    draw_person(ctx, P2, O_(shirt='#ffafcc', dress='#ffafcc', pants='#ffafcc', shoes='#fff', tag=None),
                860, 1520, 520, 'l', t, 'dance', 'happy', phase=0.8)
    chip(ctx, 'OUT FIRST • 1979', 540, 1330, t, 1.2, size=30)


# ================================================================ S4 New Jersey: Sylvia Robinson + the trio
def scene4(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1200, [(0, '#ff9e00'), (1, '#ffd6a5')])
    # suburban storefront
    rect(ctx, 160, 420, 760, 640, '#7f5539')
    fill_rrect(ctx, 220, 450, 640, 90, 8, '#1a0f08')
    text(ctx, 'SUGAR HILL RECORDS', 540, 495, 38, THEME['gold'])
    rect(ctx, 250, 580, 260, 300, '#bde0fe')
    rect(ctx, 570, 580, 260, 480, '#3d2b1f')
    fill_ellipse(ctx, 800, 830, 10, 10, '#ffb703')
    text(ctx, 'NEW JERSEY • 1979', 380, 640, 26, '#1a0f08')
    rect(ctx, 0, 1060, W, H - 1060, '#8d99ae')
    rect(ctx, 0, 1060, W, 30, '#adb5bd')
    # Sylvia presents the three unknowns
    draw_person(ctx, SYLVIA, O_SYLVIA, 295, 1500, 540, 'r', t, 'idle_talk', 'happy', talk=t < 2.0, phase=0.1)
    order = [(MIKE, O_MIKE, 485, 0), (GEE, O_GEE, 632, 0), (HANK, O_HANK, 778, 0)]
    for k, (P, O, x, ap) in enumerate(order):
        ap = 6.6 - 2.1 + k * 0.95  # each steps in as they are named (slide starts 19.16)
        p = ease(clamp((t - ap) / 0.6))
        if p <= 0:
            continue
        xx = lerp(x + 50, x, p)
        draw_person(ctx, P, O, xx, 1500 + k * 6, 500 + (20 if k == 2 else 0), 'l' if p < 1 else 'front', t,
                    'walk' if p < 1 else ('cheer_one' if k == 0 else 'stand'), 'happy', phase=k)
    chip(ctx, 'THREE UNKNOWNS', 540, 935, t, 4.8, size=30)


# ================================================================ S5 one take, live band replaying "Good Times"
def scene5(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3d2b1f'), (1, '#1a0f08')])
    for k in range(12):
        rect(ctx, 160 + k * 66, 380, 56, 760, '#5a3a22' if k % 2 else '#6b4428')
    # reel-to-reel on the back wall
    fill_rrect(ctx, 330, 420, 420, 230, 12, '#222')
    for cx_ in (430, 650):
        ctx.save()
        ctx.translate(cx_, 515)
        ctx.rotate(t * 3)
        fill_ellipse(ctx, 0, 0, 70, 70, '#555')
        for k in range(3):
            ctx.rotate(2 * PI / 3)
            fill_ellipse(ctx, 0, -38, 16, 16, '#222')
        ctx.restore()
    fill_rrect(ctx, 470, 600, 140, 34, 6, '#e63946' if int(t * 2) % 2 else '#7a1c24')
    text(ctx, 'TAKE 1', 540, 617, 22, '#fff')
    # the trio around one mic
    line(ctx, 540, 900, 540, 1240, 6, '#999')
    fill_ellipse(ctx, 540, 890, 22, 30, '#444')
    draw_person(ctx, MIKE, O_MIKE, 360, 1250, 470, 'r', t, 'mic', 'talk', talk=True, phase=0.1)
    draw_person(ctx, HANK, O_HANK, 720, 1250, 490, 'l', t, 'clap', 'happy', phase=0.6)
    draw_person(ctx, GEE, O_GEE, 540, 1290, 450, 'front', t, 'dance', 'cheer', phase=0.3)
    # band silhouettes through the booth glass (backs, unnamed session players)
    rect(ctx, 0, 1300, W, H - 1300, '#2b1b10')
    for k, x in enumerate((300, 780)):
        fill_ellipse(ctx, x, 1420, 120, 40, '#111', 0.7)
    chip(ctx, '"GOOD TIMES" REPLAYED LIVE', 540, 1360, t, 2.4, size=26)


# ================================================================ S6 credit: Chic writers + Grandmaster Caz's notebook
def scene6(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#023047'), (1, '#011627')])
    # top half: songwriting credit sheet gets stamped
    fill_rrect(ctx, 220, 400, 640, 330, 10, '#fefae0')
    text(ctx, 'SONGWRITING CREDIT', 540, 450, 30, '#1a0f08')
    text(ctx, '"RAPPER\'S DELIGHT"', 540, 510, 32, '#9d0208')
    text(ctx, '+ CHIC\'S WRITERS', 540, 580, 34, '#1a0f08')
    if t > 1.4:
        p = ease_out_back(clamp((t - 1.4) / 0.3))
        ctx.save()
        ctx.translate(700, 660)
        ctx.rotate(-0.2)
        ctx.scale(p, p)
        rrect(ctx, -110, -36, 220, 72, 10)
        ctx.set_line_width(6)
        col(ctx, '#2a9d8f')
        ctx.stroke()
        text(ctx, 'CREDITED', 0, 0, 34, '#2a9d8f')
        ctx.restore()
    # bottom: Bronx park bench at night, Caz with his rhyme notebook
    rect(ctx, 0, 1000, W, H - 1000, '#1b263b')
    for k in range(5):
        fill_ellipse(ctx, 220 + k * 170, 1010, 6, 6, '#ffe066', 0.8)
    rect(ctx, 600, 1330, 300, 26, '#6b4428')
    rect(ctx, 600, 1270, 300, 20, '#6b4428')
    draw_person(ctx, CAZ, O_CAZ, 380, 1540, 560, 'r', t, 'write', 'serious', phase=0.2, gaze=(1, 0.4))
    # notebook pages fluttering away
    for k in range(4):
        f = ((t * 0.35 + k * 0.25) % 1)
        x = lerp(520, 880, f)
        y = lerp(1240, 900, f) + math.sin(t * 3 + k) * 20
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(math.sin(t * 2 + k) * 0.5)
        fill_rrect(ctx, -34, -24, 68, 48, 4, '#ffffff', 0.9)
        for j in range(3):
            line(ctx, -24, -10 + j * 10, 24, -10 + j * 10, 2, '#8ecae6')
        ctx.restore()
    if t > 4.6:
        chip(ctx, 'UNCREDITED', 700, 1120, t, 4.6, bg='#e63946', fg='#fff', size=30)


# ================================================================ S7 radio station: #4 R&B, first Top 40 rap hit
def scene7(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3a0ca3'), (1, '#10002b')])
    # chart board
    fill_rrect(ctx, 220, 390, 640, 470, 14, '#1a0f08')
    text(ctx, 'THIS WEEK\'S CHART', 540, 440, 30, THEME['gold'])
    rows = [('R&B', '#4', 2.0), ('POP', 'TOP 40', 4.6)]
    for i, (a, b, ap) in enumerate(rows):
        y = 540 + i * 150
        fill_rrect(ctx, 260, y - 50, 560, 110, 10, '#2b2440')
        text(ctx, a, 380, y + 4, 44, '#ffffff')
        if t > ap:
            p = ease_out_back(clamp((t - ap) / 0.4))
            ctx.save()
            ctx.translate(660, y + 4)
            ctx.scale(p, p)
            text(ctx, b, 0, 0, 56, THEME['gold'], outline='#000', ow=4)
            ctx.restore()
    # DJ in the booth with ON AIR light, listener dancing
    fill_rrect(ctx, 640, 900, 220, 70, 10, '#e63946' if int(t * 2) % 2 else '#6a040f')
    text(ctx, 'ON AIR', 750, 935, 34, '#fff')
    rect(ctx, 0, 1200, W, H - 1200, '#240046')
    fill_rrect(ctx, 200, 1180, 380, 80, 10, '#444')
    vinyl45(ctx, 300, 1170, 55, t, label='#ffb703', txt='')
    dj = Person('#6b3e26', 'afro', '#0d0907', facial='mustache', build=1.1)
    draw_person(ctx, dj, O_(shirt='#ffb703', pants='#3d2b1f', shoes='#111', tag='RADIO DJ', collar=True, jacket='#5a189a'),
                420, 1500, 540, 'r', t, 'cheer_one' if t > 4.6 else 'point', 'cheer', phase=0.3)
    fan = Person('#c68642', 'curly', '#1a120c', female=True, lashes=True, earrings='hoop_gold')
    draw_person(ctx, fan, O_(shirt='#ffafcc', pants='#e9d8a6', shoes='#fff', collar=True), 780, 1500, 520, 'l', t, 'dance',
                'happy', phase=0.6)


# ================================================================ S8 Library of Congress, 2012
def scene8(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#e9e3d5'), (1, '#c9b99a')])
    # marble hall columns + dome arch
    ctx.arc(540, 900, 380, PI, 2 * PI)
    ctx.set_line_width(26)
    col(ctx, '#a68a64')
    ctx.stroke()
    for x in (220, 400, 680, 860):
        rect(ctx, x - 30, 520, 60, 680, '#f1e9da')
        rect(ctx, x - 40, 500, 80, 30, '#d6c7a8')
        for k in range(3):
            line(ctx, x - 14 + k * 14, 540, x - 14 + k * 14, 1190, 2, '#d6c7a8')
    text(ctx, 'LIBRARY OF CONGRESS', 540, 450, 34, '#5a3a22')
    # glass case with the record
    fill_rrect(ctx, 400, 860, 280, 220, 12, '#bde0fe', 0.6)
    vinyl45(ctx, 540, 970, 80, t * 0.3, label='#9d0208', txt='1979')
    rect(ctx, 380, 1080, 320, 140, '#6b4428')
    radial_glow(ctx, 540, 960, 200, '#fff3c4', 0.35 + 0.1 * math.sin(t * 3))
    chip(ctx, '2012 • PRESERVED', 540, 800, t, 0.5, size=28)
    # visitors (backs) looking at the case
    rng = random.Random(12)
    for i in range(5):
        P, O = crowd_person(rng)
        draw_person(ctx, P, O, 240 + i * 150, 1720, 500, 'back', t, 'point' if i == 2 else 'stand', 'happy',
                    phase=i * 0.4, upper_only=True)


# ================================================================ S9 verdict: scoreboard back on the game show
def scene9(ctx, t, tg):
    contestant, o_c = game_show(ctx, t)
    text(ctx, 'FIRST RAP HIT?', 540, 480, 40, '#ffffff', outline='#000', ow=4)
    if t > 0.9:
        text(ctx, 'YES ✓', 540, 540, 46, '#52b788', outline='#000', ow=4, a=clamp((t - 0.9) / 0.3))
    text(ctx, 'FIRST RAP RECORD?', 540, 610, 40, '#ffffff', outline='#000', ow=4)
    if t > 3.2:
        text(ctx, 'NO ✗', 540, 665, 46, '#e63946', outline='#000', ow=4, a=clamp((t - 3.2) / 0.3))
    draw_person(ctx, HOST, O_HOST, 320, 1210, 520, 'r', t, 'idle_talk', 'happy', talk=True, phase=0.2)
    draw_person(ctx, contestant, o_c, 730, 1180, 500, 'l', t, 'clap' if t > 3.2 else 'stand', 'happy', phase=0.5)
    rng = random.Random(4)
    for i in range(6):
        P, O = crowd_person(rng)
        draw_person(ctx, P, O, 210 + i * 132, 1760, 470, 'back', t, 'cheer' if t > 3.2 else 'clap', 'happy',
                    phase=i * 0.3, upper_only=True)


# ================================================================ S10 outro: cassette + 45 (no humans)
def scene10(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#1a0f08'), (1, '#3a1d0b')])
    for k in range(10):
        fill_ellipse(ctx, 200 + (k * 97) % 700, 300 + (k * 173) % 1400, 3, 3, '#ffe066', 0.4 + 0.5 * abs(math.sin(t * 2 + k)))
    vinyl45(ctx, 540, 1120, 230, t, label=THEME['red'], txt='1979')
    lines = [('Stay tuned to', '#ffffff', 58), ('gangstashorts', THEME['gold'], 92),
             ('for more Hip Hop', '#ffffff', 58), ("legends' stories!", THEME['red'], 62)]
    for k, (s, c, sz) in enumerate(lines):
        p = ease_out_back(clamp((t - 0.1 - k * 0.15) / 0.45))
        ctx.save()
        ctx.translate(540, 420 + k * 95)
        ctx.scale(p, p)
        text(ctx, s, 0, 0, sz, c, outline='#000000', ow=7, shadow=True)
        ctx.restore()


SLIDES = [
    dict(name='01_hook', title='MYTH BUSTED', start=0.0, end=6.5, fn=scene1, trivia=True),
    dict(name='02_king_tim', title='1979', start=6.5, end=13.6, fn=scene2),
    dict(name='03_b_side', title='THE B-SIDE', start=13.6, end=19.1, fn=scene3),
    dict(name='04_sugar_hill', title='SUGAR HILL', start=19.1, end=29.05, fn=scene4),
    dict(name='05_one_take', title='ONE TAKE', start=29.05, end=34.6, fn=scene5),
    dict(name='06_the_credit', title='THE CREDIT', start=34.6, end=41.35, fn=scene6),
    dict(name='07_the_charts', title='THE CHARTS', start=41.35, end=47.6, fn=scene7),
    dict(name='08_preserved', title='PRESERVED', start=47.6, end=51.05, fn=scene8),
    dict(name='09_the_verdict', title='THE VERDICT', start=51.05, end=55.05, fn=scene9),
    dict(name='10_stay_tuned', title='STAY TUNED', start=55.05, end=59.5, fn=scene10),
]
