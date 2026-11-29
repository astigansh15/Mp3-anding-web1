"""Scenes for: How Wu-Tang Clan fused Shaolin kung fu with rap (long-form, ~6:10)."""
from batch2_common import *
from scenes_nwa import (label, stamp, night_city, museum, pyramid, counter, ban_sign, bench, courtroom_bg,
                        police_lights)

PREFIX = 'gangstashorts_wu_kungfu'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#ffcc00', red='#d62828', black='#0b0b0b')
RED = '#d62828'
GOLD = '#ffcc00'

# cast (approximate looks, no real likeness)
RZA = Person('#6b3e26', 'short', '#0d0907', facial='goatee', build=1.1)
GZA = Person('#5a3424', 'short', '#0d0907', facial='goatee', build=1.05)
ODB = Person('#4f2c1d', 'braids_long', '#0d0907', facial='goatee', build=1.05)
METH = Person('#6b3e26', 'cornrows', '#0d0907', build=1.15)
RAE = Person('#6b3e26', 'short', '#0d0907', facial='beard', build=1.1)
GHOST = Person('#3d2314', 'short', '#0d0907', facial='mustache', build=1.2)
DECK = Person('#5a3424', 'fade', '#0d0907', build=1.0)
UGOD = Person('#4f2c1d', 'bald', '#0d0907', facial='goatee', build=1.3)
MASTA = Person('#5a3424', 'short', '#0d0907', facial='beard', build=1.0)
KID = Person('#6b3e26', 'short', '#0d0907', build=0.8)
MONK = Person('#e0ac69', 'bald', '#111111', build=1.1)
SWORD = Person('#e0ac69', 'bun', '#111111', facial='mustache', build=1.05)
LORD = Person('#e0ac69', 'long', '#111111', facial='mustache', build=1.25)
SHI = Person('#e0ac69', 'bald', '#111111', build=1.0)
JUDGE = Person('#f1c27d', 'gray_short', '#9a9a9a', glasses=True, build=1.15, age=1)


def wu(tag, shirt='#111111', hat=None, **kw):
    return O_(shirt=shirt, pants='#1f1f1f', shoes='#d4a373', tag=tag, fit='baggy', hat=hat, chain='gold', **kw)


O_RZA = wu('RZA', '#ffcc00')
O_GZA = wu('GZA')
O_ODB = wu("OL' DIRTY", '#2b2b2b')
O_METH = wu('METHOD MAN', hat=('beanie', '#111'))
O_RAE = wu('RAEKWON', '#3a3a3a')
O_GHOST = wu('GHOSTFACE', '#ffcc00')
O_DECK = wu('INSPECTAH DECK', '#2b2b2b')
O_UGOD = wu('U-GOD')
O_MASTA = wu('MASTA KILLA', '#3a3a3a')
CLAN = [(RZA, O_RZA), (GZA, O_GZA), (ODB, O_ODB), (METH, O_METH), (RAE, O_RAE), (GHOST, O_GHOST), (DECK, O_DECK),
        (UGOD, O_UGOD), (MASTA, O_MASTA)]
# proper attire: Shaolin monk robes, Wu-Tang swordsman robes, Qing lord robes, judge robe
O_MONK = O_(shirt='#f48c06', pants='#e85d04', shoes='#3d2b1f', sleeves='long', collar=True)
O_SWORD = O_(shirt='#1d3557', jacket='#14213d', pants='#1d3557', shoes='#111', sleeves='long', collar=True)
O_LORD = O_(shirt='#7a1f2b', jacket='#3d0b12', pants='#3d0b12', shoes='#111', sleeves='long', chain='gold', collar=True,
            tex={'jacket': 'satin'})
O_SHI = O_(shirt='#f48c06', pants='#f48c06', shoes='#3d2b1f', sleeves='long', tag='SHI YAN MING', collar=True)
O_JUDGE = judge_robe('JUDGE')


def sword(ctx, x, y, h, ang=-0.5, flip=1, glint=0.0):
    """straight jian sword held by a figure standing at x (feet y, height h)."""
    ctx.save()
    ctx.translate(x + flip * h * 0.26, y - h * 0.62)
    ctx.rotate(ang * flip)
    L = h * 0.55
    line(ctx, 0, 0, flip * L, 0, h * 0.018, '#e9ecef')
    line(ctx, 0, 0, flip * L, 0, h * 0.006, '#adb5bd')
    rect(ctx, -flip * h * 0.06 if flip > 0 else 0, -h * 0.035, h * 0.06, h * 0.07, '#d4af37')
    line(ctx, -flip * h * 0.12, 0, 0, 0, h * 0.025, '#5a3714')
    if glint:
        star(ctx, flip * L * 0.8, 0, h * 0.05, h * 0.015, 4, 0, '#ffffff', glint)
    ctx.restore()


def temple(ctx, x, y, s, c='#9d0208', roof='#3d2b1f'):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rect(ctx, -200, -240, 400, 240, c)
    for k in range(4):
        rect(ctx, -170 + k * 105, -230, 22, 230, '#6a040f')
    poly(ctx, [(-280, -240), (0, -340), (280, -240), (240, -220), (-240, -220)], roof)
    poly(ctx, [(-300, -250), (-250, -275), (-250, -240)], roof)
    poly(ctx, [(300, -250), (250, -275), (250, -240)], roof)
    fill_rrect(ctx, -60, -120, 120, 120, 6, '#2b1a10')
    ctx.restore()


def marquee(ctx, x, y, w, txt, t, c='#ffcc00'):
    fill_rrect(ctx, x - w / 2, y - 50, w, 100, 6, '#111')
    for k in range(int(w // 24)):
        on = (int(t * 6) + k) % 3 == 0
        fill_ellipse(ctx, x - w / 2 + 12 + k * 24, y - 42, 5, 5, '#ffd166' if on else '#5a4a1a')
        fill_ellipse(ctx, x - w / 2 + 12 + k * 24, y + 42, 5, 5, '#ffd166' if not on else '#5a4a1a')
    text(ctx, txt, x, y, fit_size(ctx, txt, w - 40, 34), c)


def vhs(ctx, x, y, s, title, c='#d62828'):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    fill_rrect(ctx, -60, -110, 120, 220, 6, '#111')
    fill_rrect(ctx, -50, -95, 100, 150, 4, c)
    for i, wd in enumerate(title.split()[:4]):
        text(ctx, wd, 0, -70 + i * 30, 18, '#fff')
    ctx.restore()


def tv(ctx, x, y, w, h, t, content=None):
    fill_rrect(ctx, x - w / 2 - 20, y - h / 2 - 20, w + 40, h + 40, 18, '#3d2b1f')
    fill_rrect(ctx, x - w / 2, y - h / 2, w, h, 10, '#111')
    ctx.save()
    rrect(ctx, x - w / 2, y - h / 2, w, h, 10)
    ctx.clip()
    vgrad(ctx, x - w / 2, y - h / 2, w, h, [(0, '#ffb703'), (1, '#9d0208')])
    if content:
        content(ctx, x, y, w, h, t)
    for k in range(0, int(h), 6):
        rect(ctx, x - w / 2, y - h / 2 + k, w, 2, '#000', 0.12)
    ctx.restore()


def mini_fight(ctx, x, y, w, h, t):
    sc = h / 3
    p = math.sin(t * 6)
    draw_person(ctx, MONK, O_MONK, x - w * 0.18, y + h * 0.45, sc * 2.6, 'r', t, 'punch', 'angry', phase=0.1)
    draw_person(ctx, SWORD, O_SWORD, x + w * 0.18, y + h * 0.45, sc * 2.6, 'l', t, 'guard', 'angry', phase=0.6)
    sword(ctx, x + w * 0.18, y + h * 0.45, sc * 2.6, -0.3 + 0.2 * p, -1)


def clan_line(ctx, t, tg, appear=None, y=1500, h=380):
    for k, (P, O) in enumerate(CLAN):
        if appear is not None and tg < appear[k]:
            continue
        x = 200 + k * 85
        draw_person(ctx, P, O, x, y + (k % 2) * 40, h, 'front', t, 'stand' if k % 3 else 'cheer_one', 'serious', phase=k * 0.3)


def album_36(ctx, x, y, s, t=0.0):
    """Enter the Wu-Tang (36 Chambers) colour scheme: black cover, grayscale masked figures, white + yellow type (no logo)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    fill_rrect(ctx, -250, -250, 500, 500, 6, '#0a0a0a')
    vgrad(ctx, -230, -150, 460, 300, [(0, '#5a5a5a'), (1, '#1e1e1e')])
    for k in range(6):
        hx = -190 + k * 76
        fill_ellipse(ctx, hx, -20 + (k % 2) * 18, 34, 42, '#8a8a8a')
        fill_ellipse(ctx, hx, -20 + (k % 2) * 18, 30, 38, '#2b2b2b', 0.85)
        fill_ellipse(ctx, hx - 10, -28 + (k % 2) * 18, 5, 3, '#cfcfcf')
        fill_ellipse(ctx, hx + 10, -28 + (k % 2) * 18, 5, 3, '#cfcfcf')
        rect(ctx, hx - 38, 22 + (k % 2) * 18, 76, 130, '#3a3a3a')
    text(ctx, 'WU-TANG CLAN', 0, -200, 40, '#ffcc00')
    text(ctx, 'ENTER THE WU-TANG', 0, 190, 30, '#ffffff')
    text(ctx, '(36 CHAMBERS)', 0, 228, 26, '#ffcc00')
    ctx.restore()


# ------------------------------------------------------------------ scenes
def s_42nd(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#03045e'), (1, '#000000')])
    night_city(ctx, t, 1150, c='#10002b', win='#ff006e', seed=4)
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    marquee(ctx, 380, 760, 400, 'KUNG FU DOUBLE FEATURE', t)
    marquee(ctx, 720, 920, 360, 'SHAOLIN TONIGHT', t, '#ff006e')
    for k in range(5):
        radial_glow(ctx, 200 + k * 170, 1150, 120, ['#ff006e', '#ffcc00', '#3a86ff'][k % 3], 0.25)
    label(ctx, 'NEW YORK CITY', '1992', tg, 0.2, y=470, until=3.7)
    label(ctx, '42ND STREET', 'CHEAP GRINDHOUSE MOVIE THEATERS', tg, 3.8, y=470)
    if tg > 10.8:
        p = clamp((tg - 10.8) / 6)
        draw_person(ctx, RZA, O_RZA, lerp(300, 430, p), 1560, 520, 'back', t, 'walk', 'serious', phase=0.2)
        draw_person(ctx, ODB, O_ODB, lerp(480, 610, p), 1580, 520, 'back', t, 'walk', 'happy', phase=0.6)
        chip(ctx, 'TWO COUSINS · STATEN ISLAND', 540, 600, tg, 11.0, bg=GOLD, fg='#111', size=26)


def s_name(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#1a0a0a'), (1, '#000000')])
    for r in range(3):
        for c in range(6):
            fill_rrect(ctx, 180 + c * 125, 1250 + r * 110, 100, 70, 10, '#5a0a0a')
    if tg < 24.9:
        tv(ctx, 540, 760, 640, 400, t, mini_fight)
        label(ctx, 'SHAOLIN AND WU TANG', 'HONG KONG KUNG FU FILM · 1983', tg, 18.6, y=470)
        if tg > 21.1:
            stamp(ctx, 'A NAME', tg, 21.1, y=1080, size=100, red=(-1,))
    elif tg < 31.8:
        draw_person(ctx, RZA, O_RZA, 380, 1560, 500, 'r', t, 'idle_talk', 'happy', talk=True, phase=0.2)
        draw_person(ctx, ODB, O_ODB, 700, 1560, 500, 'l', t, 'cheer_one', 'happy', phase=0.5)
        for k, (s_, ap) in enumerate((('A SOUND', 25.0), ('A LANGUAGE', 27.3), ('A WHOLE WORLD', 28.8))):
            if tg < ap:
                continue
            y = 480 + k * 150
            chip(ctx, s_, 620, y, tg, ap, bg=[GOLD, '#fff', RED][k], fg='#111' if k < 2 else '#fff', size=36)
            ix = 300
            if k == 0:
                fill_rrect(ctx, ix - 40, y - 40, 80, 80, 10, '#222')
                fill_ellipse(ctx, ix, y, 26 + 3 * abs(math.sin(t * 9)), 26 + 3 * abs(math.sin(t * 9)), '#555')
            elif k == 1:
                fill_rrect(ctx, ix - 50, y - 36, 100, 64, 18, '#fff')
                poly(ctx, [(ix - 20, y + 26), (ix - 30, y + 50), (ix, y + 26)], '#fff')
                for d in range(3):
                    fill_ellipse(ctx, ix - 22 + d * 22, y - 4, 7, 7, '#111')
            else:
                fill_ellipse(ctx, ix, y, 42, 42, '#219ebc')
                fill_ellipse(ctx, ix - 10, y - 8, 18, 12, '#2d6a4f')
                fill_ellipse(ctx, ix + 14, y + 12, 12, 9, '#2d6a4f')
    elif tg < 36.2:
        ctx.save()
        ctx.translate(540, 700)
        ctx.rotate(t * 1.5)
        fill_ellipse(ctx, 0, 0, 150, 150, '#2b2b2b')
        for k in range(6):
            a = k * math.pi / 3
            fill_ellipse(ctx, 85 * math.cos(a), 85 * math.sin(a), 32, 32, '#0b0b0b')
        fill_ellipse(ctx, 0, 0, 22, 22, GOLD)
        ctx.restore()
        stamp(ctx, '1 FILM → 9 MEN', tg, 31.9, y=470, size=80, red=(1,))
        clan_line(ctx, t, tg, None, y=1500, h=360)
    else:
        # cassette rewinding + clock spinning backwards
        ctx.save()
        ctx.translate(540, 1000)
        fill_ellipse(ctx, 0, 0, 170, 170, '#f1faee')
        ctx.arc(0, 0, 170, 0, 2 * math.pi)
        ctx.set_line_width(14)
        col(ctx, GOLD)
        ctx.stroke()
        for k in range(12):
            a = k * math.pi / 6
            line(ctx, 140 * math.cos(a), 140 * math.sin(a), 155 * math.cos(a), 155 * math.sin(a), 6, '#111')
        a1 = -t * 9
        line(ctx, 0, 0, 120 * math.sin(a1), -120 * math.cos(a1), 10, '#111')
        line(ctx, 0, 0, 80 * math.sin(a1 / 12), -80 * math.cos(a1 / 12), 14, RED)
        ctx.restore()
        stamp(ctx, 'GO BACK', tg, 36.2, y=560, size=110, red=(-1,))
        for k in range(3):
            x = 420 + k * 120 - ((tg * 220) % 120)
            poly(ctx, [(x, 1290), (x + 60, 1250), (x + 60, 1330)], GOLD, 0.85)


def s_brooklyn(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1150, [(0, '#ffd6a5'), (1, '#e76f51')])
    for k in range(5):
        rect(ctx, 160 + k * 155, 520, 150, 630, '#8d5524' if k % 2 else '#7f4f24')
        for r in range(4):
            fill_rrect(ctx, 180 + k * 155, 560 + r * 140, 50, 80, 3, '#ffe8a3')
            fill_rrect(ctx, 245 + k * 155, 560 + r * 140, 50, 80, 3, '#ffe8a3')
    rect(ctx, 0, 1150, W, H - 1150, '#6c757d')
    if tg < 50.2:
        label(ctx, 'BROOKLYN', 'ROBERT DIGGS IS BORN · 1969', tg, 39.2, y=430, until=43.2)
        if tg > 43.3:
            fill_rrect(ctx, 560, 1300, 200, 110, 14, '#222')
            for cx_ in (610, 710):
                r = 34 + 4 * abs(math.sin(t * 8))
                fill_ellipse(ctx, cx_, 1355, r, r, '#555')
            label(ctx, 'AGE 9', 'HEARS HIP HOP FOR THE FIRST TIME', tg, 43.4, y=430, until=47.0)
        if tg > 47.1:
            label(ctx, 'AGE 11', 'ALREADY IN RAP BATTLES', tg, 47.2, y=430)
        draw_person(ctx, KID, O_(shirt='#3a86ff', pants='#1d3557', shoes='#fff', tag='ROBERT'), 400, 1540, 420, 'front', t,
                    'mic' if tg > 47.1 else 'dance', 'happy', talk=tg > 47.1, phase=0.3)
    elif tg < 59.2:
        label(ctx, '1981', 'A GROUP WITH HIS COUSINS', tg, 50.3, y=430)
        for k, (P, O, x) in enumerate(((GZA, O_GZA, 300), (RZA, O_RZA, 540), (ODB, O_ODB, 780))):
            draw_person(ctx, P, O, x, 1540, 480, 'front', t, 'cheer_one' if k == 1 else 'stand', 'happy', phase=k * 0.4)
        if tg > 55.4:
            chip(ctx, 'GZA · RZA · ODB', 540, 600, tg, 55.4, bg=GOLD, fg='#111', size=34)
    else:
        fill_rrect(ctx, 300, 500, 480, 560, 10, '#fdfaf2')
        text(ctx, 'RECORD DEAL', 540, 560, 36, '#111')
        for i in range(6):
            line(ctx, 350, 630 + i * 50, 730, 630 + i * 50, 6, '#adb5bd')
        text(ctx, 'PRINCE RAKEEM', 540, 960, 34, RED)
        label(ctx, '1989', 'SIGNED AS A SOLO RAPPER', tg, 59.3, y=430)
        if tg > 64.6:
            stamp(ctx, "DIDN'T TAKE OFF", tg, 64.6, y=1180, size=76, red=(-1,))


def s_trial(ctx, t, tg):
    courtroom_bg(ctx, t)
    bench(ctx, 540, 900, 440)
    draw_person(ctx, JUDGE, O_JUDGE, 540, 960, 420, 'front', t, 'gavel_once' if 72.4 < tg < 73.6 else 'idle_talk', 'serious',
                phase=0.1, upper_only=True)
    smile = tg > 74.4
    draw_person(ctx, RZA, O_(shirt='#f1faee', jacket='#2b2d42', pants='#2b2d42', shoes='#111', tie='#7a1f2b', collar=True,
                              tag='ROBERT DIGGS'), 540, 1560, 560, 'back' if tg < 72.6 else 'front', t,
                'stand' if not smile else 'cheer_one', 'happy' if smile else 'worried', phase=0.2)
    if tg < 72.6:
        label(ctx, 'OHIO', 'CHARGED WITH ATTEMPTED MURDER', tg, 69.5, y=470)
    elif tg < 74.4:
        stamp(ctx, 'NOT GUILTY', tg, 72.6, y=520, size=100, red=(-1,))
    elif tg < 82.8:
        label(ctx, 'HIS FACE "STUCK IN A SMILE"', 'FOR 3 DAYS · HIS WORDS', tg, 74.5, y=470)
    else:
        stamp(ctx, 'SECOND CHANCE', tg, 82.8, y=520, size=90, red=(-1,))


def s_obsession(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#240046'), (1, '#0b0b0b')])
    rect(ctx, 0, 1150, W, H - 1150, '#3d2b1f')
    tv(ctx, 540, 760, 560, 380, t, mini_fight)
    for k in range(6):
        vhs(ctx, 220 + (k % 3) * 70, 1220 + (k // 3) * 12, 0.45, 'KUNG FU', ['#d62828', '#ffcc00', '#3a86ff'][k % 3])
    draw_person(ctx, RZA, O_RZA, 760, 1560, 520, 'l', t, 'stand', 'happy', phase=0.2)
    if tg < 97.9:
        label(ctx, 'THE OBSESSION', 'KUNG FU MOVIES · OVER AND OVER', tg, 86.8, y=470)
    elif tg < 102.8:
        label(ctx, 'FAVORITES', 'FIVE DEADLY VENOMS · THE 36TH CHAMBER OF SHAOLIN', tg, 98.0, y=470)
    else:
        for k, (s, ap) in enumerate((('DISCIPLINE', 104.6), ('LOYALTY', 106.5), ('TRAINING', 107.4), ('RESPECT', 108.4))):
            chip(ctx, s, 300 + (k % 2) * 480, 460 + (k // 2) * 90, tg, ap, bg=GOLD if k % 2 else RED, fg='#111' if k % 2 else '#fff',
                 size=30)


def s_formula(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#003049'), (1, '#0b0b0b')])
    rect(ctx, 0, 1150, W, H - 1150, '#2b2b2b')
    for k in range(4):
        rect(ctx, 170 + k * 200, 560, 170, 590, '#6c584c')
        for r in range(6):
            fill_rrect(ctx, 185 + k * 200, 590 + r * 90, 40, 50, 3, '#ffd166' if (r + k) % 3 else '#2b2b2b')
    draw_person(ctx, RZA, O_RZA, 380, 1560, 520, 'r', t, 'idle_talk', 'happy', talk=True, phase=0.2)
    draw_person(ctx, GHOST, O_GHOST, 720, 1560, 540, 'l', t, 'stand' if tg < 118.2 else 'cheer_one', 'happy', phase=0.5)
    if tg < 118.2:
        label(ctx, 'DENNIS COLES', 'STAPLETON HOUSES · LATER GHOSTFACE KILLAH', tg, 111.0, y=470)
    elif tg < 125.3:
        for k, (s, ap) in enumerate((('KUNG FU PHILOSOPHY', 118.3), ('+ FIVE PERCENT TEACHINGS', 120.2), ('+ COMIC BOOKS', 122.6))):
            chip(ctx, s, 540, 460 + k * 90, tg, ap, bg=[GOLD, '#fff', RED][k], fg='#111' if k < 2 else '#fff', size=30)
    else:
        stamp(ctx, 'NEVER DONE BEFORE', tg, 125.4, y=520, size=80, red=(-1,))


def s_blueprint(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#ffb703'), (1, '#9d0208')])
    fill_ellipse(ctx, 540, 700, 180, 180, '#ffd166', 0.7)
    temple(ctx, 300, 1150, 0.6, '#9d0208')
    temple(ctx, 780, 1150, 0.6, '#1d3557', '#0b132b')
    rect(ctx, 0, 1150, W, H - 1150, '#7f5539')
    if tg < 137.9:
        label(ctx, 'THE FILM: TWO RIVAL SCHOOLS', 'SHAOLIN FISTS VS WU-TANG SWORDS', tg, 132.1, y=470)
    combine = tg > 146.8
    xm = 330 if not combine else 400
    xs = 750 if not combine else 680
    draw_person(ctx, MONK, O_MONK, xm, 1560, 500, 'r', t, 'punch' if tg < 143.8 or combine else 'guard', 'angry', phase=0.1)
    draw_person(ctx, SWORD, O_SWORD, xs, 1560, 500, 'l', t, 'guard', 'angry', phase=0.6)
    sword(ctx, xs, 1560, 500, -0.5 + 0.25 * math.sin(t * 5), -1, glint=0.8 if int(t * 3) % 2 else 0)
    if 137.9 < tg:
        lord_down = tg > 150.4
        draw_person(ctx, LORD, O_LORD, 540, 1380 if not lord_down else 1420, 420, 'front', t,
                    'point' if not lord_down else 'stumble', 'angry' if not lord_down else 'shock', phase=0.4,
                    rot=0.0 if not lord_down else 0.5)
        if tg < 143.8:
            label(ctx, 'AN EVIL LORD', 'TRICKS THEM INTO DESTROYING EACH OTHER', tg, 138.0, y=470)
        elif tg < 146.8:
            label(ctx, 'THE FINAL BATTLE', None, tg, 143.9, y=470)
        elif tg < 154.2:
            label(ctx, 'FISTS + SWORDS COMBINED', 'THE LORD IS BEATEN', tg, 146.9, y=470)
    if tg > 154.2:
        stamp(ctx, 'TWO STYLES. ONE TEAM.', tg, 154.2, y=640, size=70, red=(2, 3))
        if tg > 155.4:
            chip(ctx, 'REMEMBER THAT', 540, 760, tg, 155.4, bg='#111', fg=GOLD, size=30)


def s_clan(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#111111'), (1, '#000000')])
    radial_glow(ctx, 540, 800, 520, GOLD, 0.15)
    if tg < 181.8:
        # W logo
        text(ctx, 'WU-TANG', 540, 600, 110, GOLD, outline='#000', ow=8, shadow=True)
        text(ctx, 'CLAN', 540, 720, 90, '#ffffff', outline='#000', ow=8, shadow=True)
        appear = [162.8, 163.4, 163.9, 165.0, 165.9, 166.7, 167.8, 168.9, 170.0]
        clan_line(ctx, t, tg, appear, y=1480, h=380)
        if tg < 172.1:
            label(ctx, 'LATE 1992', 'THE CREW COMES TOGETHER', tg, 159.6, y=870)
        elif tg < 176.6:
            label(ctx, '9 MEMBERS', 'EVERY MEMBER TAKES A NEW NAME', tg, 172.2, y=870)
        else:
            label(ctx, 'RZA = THE ABBOT', 'MASTER OF THE TEMPLE', tg, 176.7, y=870)
    else:
        vgrad(ctx, 0, 0, W, 1150, [(0, '#8ecae6'), (1, '#219ebc')])
        rect(ctx, 0, 1000, W, 150, '#023047')
        fill_rrect(ctx, 260, 880, 560, 120, 30, '#fb8500')
        rect(ctx, 320, 820, 440, 70, '#fb8500')
        text(ctx, 'STATEN ISLAND FERRY', 540, 940, 26, '#fff')
        rect(ctx, 0, 1150, W, H - 1150, '#2b2b2b')
        sign = 'SHAOLIN' if tg > 184.1 else 'STATEN ISLAND'
        fill_rrect(ctx, 290, 450, 500, 110, 10, '#2d6a4f')
        text(ctx, sign, 540, 505, fit_size(ctx, sign, 440, 54), '#fff')
        if 185.6 < tg < 188.1:
            chip(ctx, 'MONEY = "C.R.E.A.M."', 540, 640, tg, 185.6, bg=GOLD, fg='#111', size=34)
        if tg > 188.1:
            draw_person(ctx, RAE, O_RAE, 540, 1560, 520, 'front', t, 'idle_talk', 'happy', talk=True, phase=0.3)
            label(ctx, 'RAEKWON', 'MASTER OF THE SLANG', tg, 188.2, y=760)


def s_neck(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#2b2d42'), (1, '#0b0b0b')])
    rect(ctx, 0, 1150, W, H - 1150, '#3d2b1f')
    if tg < 202.2:
        fill_rrect(ctx, 460, 900, 160, 220, 20, '#a8dadc', 0.6)
        for k in range(int(clamp((tg - 197.7) / 3) * 8)):
            fill_rrect(ctx, 480 + (k % 3) * 30, 1080 - k * 20, 90, 30, 4, '#2d6a4f')
            text(ctx, '$100', 525 + (k % 3) * 30, 1095 - k * 20, 16, '#fff')
        draw_person(ctx, RZA, O_RZA, 300, 1560, 540, 'r', t, 'point', 'serious', talk=True, phase=0.2)
        label(ctx, 'THE RULE', '$100 PER VERSE ON THE FIRST SINGLE', tg, 195.7, y=470)
    elif tg < 211.5:
        vinyl45(ctx, 540, 760, 230, t * 0.8, label=GOLD, txt='')
        label(ctx, '"PROTECT YA NECK"', 'DECEMBER 1992', tg, 202.3, y=470)
        if tg > 207.2:
            line(ctx, 330, 1050, 750, 1250, 14, '#e9ecef')
            line(ctx, 750, 1050, 330, 1250, 14, '#e9ecef')
            star(ctx, 540, 1150, 60, 20, 8, t, '#ffffff', 0.6 + 0.4 * math.sin(t * 10))
            chip(ctx, '8 MEMBERS · ONE BEAT', 540, 1300, tg, 207.3, bg=RED, fg='#fff', size=30)
    else:
        fill_rrect(ctx, 380, 520, 320, 200, 20, '#222')
        fill_ellipse(ctx, 540, 620, 70, 70, '#444')
        fill_ellipse(ctx, 540, 620, 40, 40, '#1d3557')
        if int(t * 2) % 2:
            fill_ellipse(ctx, 420, 550, 10, 10, RED)
        label(ctx, 'A HOME-MOVIE VIDEO', None, tg, 211.6, y=820, until=213.5)
        if tg > 213.6:
            stamp(ctx, 'THE STREETS GO CRAZY', tg, 213.6, y=820, size=70, red=(-1,))
        crowd_backs(ctx, t, 17, acts=('hands_up', 'cheer'))


def s_chambers(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3d0b12'), (1, '#0b0b0b')])
    if tg < 230.9:
        album_36(ctx, 540, 810, 1.0, t)
        label(ctx, 'NOVEMBER 9, 1993', 'THE DEBUT ALBUM', tg, 217.3, y=430, until=224.4)
        if tg > 224.5:
            label(ctx, 'TITLE FROM 2 KUNG FU CLASSICS', 'ENTER THE DRAGON + THE 36TH CHAMBER OF SHAOLIN', tg, 224.6, y=430)
        return
    temple(ctx, 540, 1150, 1.0, '#9d0208')
    rect(ctx, 0, 1150, W, H - 1150, '#7f5539')
    lit = int(clamp((tg - 231) / 4.5) * 35)
    for i in range(36):
        x = 210 + (i % 9) * 82
        y = 420 + (i // 9) * 60
        on = i < lit or (i == 35 and tg > 235.6)
        fill_rrect(ctx, x, y, 66, 44, 5, (GOLD if i < 35 else RED) if on else '#3a3a3a')
        text(ctx, str(i + 1), x + 33, y + 22, 18, '#111' if on else '#777')
    if tg < 235.6:
        label(ctx, '35 CHAMBERS OF TRAINING', 'IN THE FILM', tg, 231.0, y=760)
    elif tg < 242.3:
        label(ctx, 'THE 36TH CHAMBER', 'KUNG FU FOR ORDINARY PEOPLE', tg, 235.7, y=760)
        draw_person(ctx, MONK, O_MONK, 540, 1560, 480, 'front', t, 'cheer_one', 'happy', phase=0.3)
    else:
        stamp(ctx, 'TEACHING THE STREETS', tg, 242.3, y=780, size=70, red=(-1,))
        clan_line(ctx, t, tg, None, y=1500, h=360)


def s_sound(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#1b263b'), (1, '#0d0d0d')])
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    if tg < 257.6:
        fill_rrect(ctx, 200, 420, 680, 340, 14, '#415a77', 0.5)
        text(ctx, 'TINY CHEAP STUDIO', 540, 460, 30, '#fff')
        if tg < 253.7:
            clan_line(ctx, t, tg, None, y=1500, h=380)
            label(ctx, 'UP TO 8 MEMBERS', 'SQUEEZED INSIDE', tg, 247.7, y=860)
        else:
            draw_person(ctx, METH, O_METH, 360, 1560, 540, 'r', t, 'mic', 'angry', talk=True, phase=0.2)
            draw_person(ctx, RAE, O_RAE, 720, 1560, 540, 'l', t, 'point', 'angry', talk=True, phase=0.5)
            label(ctx, 'BATTLE FOR EACH VERSE', None, tg, 253.8, y=860)
    elif tg < 272.0:
        fill_rrect(ctx, 220, 520, 640, 300, 12, '#111')
        for k in range(16):
            fill_rrect(ctx, 250 + (k % 8) * 75, 560 + (k // 8) * 120, 60, 90, 6, RED if (int(t * 4) + k) % 7 == 0 else '#333')
        if tg < 266.4:
            label(ctx, 'KUNG FU MOVIE DIALOGUE', 'SHAOLIN AND WU TANG · TEN TIGERS FROM KWANGTUNG', tg, 257.7, y=920)
        else:
            vinyl45(ctx, 380, 1050, 110, t, label=GOLD, txt='')
            line(ctx, 600, 960, 820, 1140, 12, '#e9ecef')
            line(ctx, 820, 960, 600, 1140, 12, '#e9ecef')
            star(ctx, 710, 1050, 50, 18, 8, t, '#ffffff', 0.5 + 0.5 * math.sin(t * 12))
            label(ctx, 'SOUL SAMPLES · DUSTY DRUMS', 'AND SWORDS CLASHING', tg, 266.5, y=1240)
    else:
        for r in range(8):
            for c in range(8):
                rect(ctx, 300 + c * 60, 560 + r * 60, 60, 60, '#f1faee' if (r + c) % 2 else '#3d2b1f')
        draw_person(ctx, MONK, O_MONK, 760, 1560, 480, 'l', t, 'punch', 'angry', phase=0.3)
        label(ctx, '"DA MYSTERY OF CHESSBOXIN\'"', 'STRATEGY AND COMBAT', tg, 272.1, y=450, until=283.5)
        if tg > 283.6:
            stamp(ctx, 'NEVER SOUNDED LIKE THIS', tg, 283.6, y=450, size=64, red=(-1,))


def s_results(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#212529'), (1, '#000000')])
    if tg < 290.4:
        rect(ctx, 220, 1280, 640, 6, '#adb5bd')
        for k, hh in enumerate((120, 180, 150, 260, 330)):
            fill_rrect(ctx, 250 + k * 120, 1280 - hh, 80, hh, 6, GOLD if k == 4 else '#4361ee')
        album_36(ctx, 820, 1130, 0.22, t)
        counter(ctx, '#{}', 41, 540, 560, 180)
        label(ctx, 'BILLBOARD 200 DEBUT', None, tg, 286.3, y=720)
        if tg > 288.5:
            fill_rrect(ctx, 180, 840, 240, 160, 10, '#222')
            fill_rrect(ctx, 196, 856, 208, 128, 6, '#4361ee')
            text(ctx, 'MTV', 300, 920, 40, '#fff')
            ban_sign(ctx, 300, 920, 95, tg, 288.6)
    elif tg < 298.0:
        n = 1 if tg < 294 else 4
        for k in range(n):
            vinyl45(ctx, 540 - (n - 1) * 95 + k * 190, 760, 90 if n > 1 else 170, t * 0.6 + k, label='#c0c0c0', txt='')
        label(ctx, 'PLATINUM · 1995' if n == 1 else '4× PLATINUM', None if n == 1 else 'NOVEMBER 2025', tg, 290.5 if n == 1 else 294.1,
              y=1080)
    else:
        museum(ctx, 540, 1100, 1.0, '#e9ecef')
        label(ctx, 'NATIONAL RECORDING REGISTRY', 'LIBRARY OF CONGRESS · 2022', tg, 298.1, y=470)


def s_forever(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#370617'), (1, '#03071e')])
    rect(ctx, 0, 1150, W, H - 1150, '#2b1a10')
    if tg < 311.7:
        temple(ctx, 540, 1150, 0.8, '#9d0208')
        draw_person(ctx, SHI, O_SHI, 380, 1560, 520, 'r', t, 'punch', 'serious', phase=0.2)
        draw_person(ctx, RZA, O_RZA, 720, 1560, 520, 'l', t, 'guard', 'serious', phase=0.5)
        label(ctx, 'A REAL SHAOLIN MONK', 'SHI YAN MING', tg, 308.0, y=470)
    elif tg < 323.3:
        fill_rrect(ctx, 330, 560, 420, 280, 10, '#111')
        for k in range(6):
            poly(ctx, [(330 + k * 70, 520), (370 + k * 70, 520), (330 + k * 70 + 30, 560), (330 + k * 70 - 10, 560)],
                 '#fff' if k % 2 else '#111')
        if tg < 314.4:
            txt, sub = 'GHOST DOG', 'SAMURAI FILM SCORE · 1999'
        elif tg < 317.7:
            txt, sub = 'KILL BILL', "QUENTIN TARANTINO'S FILMS"
        else:
            txt, sub = 'THE MAN WITH THE IRON FISTS', 'DIRECTED BY RZA · 2012'
        text(ctx, txt, 540, 700, fit_size(ctx, txt, 380, 40), '#fff')
        label(ctx, txt, sub, tg, 311.8 if tg < 314.4 else (314.5 if tg < 317.7 else 317.8), y=1000)
    elif tg < 328.2:
        # director's chair + camera
        rect(ctx, 520, 1260, 16, 280, '#5a3714')
        rect(ctx, 700, 1260, 16, 280, '#5a3714')
        fill_rrect(ctx, 500, 1200, 240, 70, 6, '#111')
        text(ctx, 'DIRECTOR', 620, 1235, 26, GOLD)
        draw_person(ctx, RZA, O_RZA, 620, 1540, 500, 'l', t, 'point', 'happy', talk=True, phase=0.3)
        fill_rrect(ctx, 220, 900, 200, 120, 12, '#222')
        fill_ellipse(ctx, 440, 960, 40, 40, '#333')
        fill_ellipse(ctx, 260, 880, 40, 40, '#333')
        fill_ellipse(ctx, 360, 880, 40, 40, '#333')
        line(ctx, 320, 1020, 320, 1260, 10, '#444')
        stamp(ctx, 'NOW MAKING THEM', tg, 323.4, y=560, size=84, red=(-1,))
    else:
        fill_rrect(ctx, 330, 640, 420, 200, 90, '#495057')
        fill_ellipse(ctx, 440, 740, 40, 40, '#212529')
        for k, c in enumerate(('#2a9d8f', '#e63946', '#3a86ff', '#ffb703')):
            fill_ellipse(ctx, 640 + (k % 2) * 40 - 20, 710 + (k // 2) * 50, 16, 16, c)
        label(ctx, 'WU-TANG: SHAOLIN STYLE', 'PLAYSTATION GAME · 1999', tg, 328.3, y=1000)


def s_hof(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#240046'), (1, '#0b0b0b')])
    if tg < 342.8:
        pyramid(ctx, 540, 900, 0.9, t)
        spots(ctx, (330, 540, 750), 1150, 160, t)
        rect(ctx, 140, 1150, 800, 40, '#240046')
        clan_line(ctx, t, tg, None, y=1500, h=360)
        label(ctx, 'NOVEMBER 14, 2026', 'ROCK AND ROLL HALL OF FAME', tg, 335.2, y=470)
    else:
        for k in range(5):
            radial_glow(ctx, 540, 900, 200 + k * 40, '#ffd166', 0.05)
        rect(ctx, 520, 860, 40, 160, '#fdfaf2')
        fill_ellipse(ctx, 540, 840 + 6 * math.sin(t * 5), 16, 30, '#ffb703')
        label(ctx, "OL' DIRTY BASTARD", 'PASSED AWAY IN 2004 · GOES IN WITH THEM', tg, 342.9, y=470)


def s_two_styles(ctx, t, tg):
    vgrad(ctx, 0, 0, 540, H, [(0, '#9d0208'), (1, '#0b0b0b')])
    ctx.save()
    ctx.rectangle(540, 0, 540, H)
    ctx.clip()
    vgrad(ctx, 540, 0, 540, H, [(0, '#ffcc00'), (1, '#0b0b0b')])
    ctx.restore()
    p = ease(clamp((tg - 355.9) / 1.5))
    draw_person(ctx, MONK, O_MONK, lerp(300, 430, p), 1560, 520, 'r', t, 'punch', 'angry', phase=0.2)
    draw_person(ctx, RZA, O_RZA, lerp(780, 650, p), 1560, 520, 'l', t, 'mic', 'cheer', talk=True, phase=0.5)
    if tg < 355.9:
        stamp(ctx, 'REMEMBER THAT MOVIE?', tg, 350.7, y=600, size=70, red=(-1,))
    elif tg < 360.6:
        stamp(ctx, 'KUNG FU + HIP HOP', tg, 358.9, y=600, size=80, red=(0, 1))
    elif tg < 362.7:
        stamp(ctx, 'TWO STYLES. ONE CLAN.', tg, 360.6, y=600, size=70, red=(-2, -1))
    else:
        fill_rrect(ctx, 330, 520, 420, 170, 12, '#fdfaf2')
        text(ctx, 'ADMIT ONE', 540, 570, 40, RED)
        text(ctx, '42ND STREET', 540, 630, 30, '#111')


def s_outro(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#111111'), (1, '#0b0b0b')])
    album_36(ctx, 540, 1250, 0.55, t)
    outro_lines(ctx, t, GOLD, RED)


SLIDES = [
    dict(name='01_42nd_street', title='42ND STREET, 1992', start=0.0, end=18.5, fn=s_42nd, trivia=True),
    dict(name='02_the_name', title='THE NAME', start=18.5, end=39.1, fn=s_name),
    dict(name='03_brooklyn', title='BROOKLYN, 1969', start=39.1, end=66.2, fn=s_brooklyn),
    dict(name='04_second_chance', title='SECOND CHANCE', start=66.2, end=86.7, fn=s_trial),
    dict(name='05_the_obsession', title='THE OBSESSION', start=86.7, end=110.9, fn=s_obsession),
    dict(name='06_the_formula', title='THE FORMULA', start=110.9, end=128.8, fn=s_formula),
    dict(name='07_the_blueprint', title='THE BLUEPRINT', start=128.8, end=159.5, fn=s_blueprint),
    dict(name='08_the_clan', title='THE CLAN', start=159.5, end=192.8, fn=s_clan),
    dict(name='09_protect_ya_neck', title='PROTECT YA NECK', start=192.8, end=217.2, fn=s_neck),
    dict(name='10_36_chambers', title='36 CHAMBERS', start=217.2, end=247.6, fn=s_chambers),
    dict(name='11_the_sound', title='THE SOUND', start=247.6, end=286.2, fn=s_sound),
    dict(name='12_the_results', title='THE RESULTS', start=286.2, end=305.7, fn=s_results),
    dict(name='13_kung_fu_forever', title='KUNG FU FOREVER', start=305.7, end=335.1, fn=s_forever),
    dict(name='14_hall_of_fame', title='HALL OF FAME', start=335.1, end=350.6, fn=s_hof),
    dict(name='15_two_styles', title='TWO STYLES', start=350.6, end=366.5, fn=s_two_styles),
    dict(name='16_stay_tuned', title='STAY TUNED', start=366.5, end=370.15, fn=s_outro),
]
