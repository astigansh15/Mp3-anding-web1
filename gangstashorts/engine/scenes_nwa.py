"""Scenes for: N.W.A - the song the FBI tried to stop (long-form story, ~6:48)."""
from batch2_common import *

PREFIX = 'gangstashorts_nwa_ftp'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#f2c14e', red='#e63946', black='#0b0b0b')
RED = THEME['red']
GOLD = THEME['gold']

# cast (approximate looks, no real likeness)
CUBE = Person('#5a3424', 'curly', '#0d0907', build=1.1)
EAZY = Person('#6b3e26', 'curly', '#0d0907', facial='mustache', build=0.9)
DRE = Person('#4f2c1d', 'short', '#0d0907', facial='goatee', build=1.2)
REN = Person('#4f2c1d', 'fade', '#0d0907', facial='goatee', build=1.05)
YELLA = Person('#7a4a2e', 'curly', '#120c08', facial='mustache', build=1.0)
COP = Person('#e0ac69', 'short', '#5a3b1e', build=1.15)
COP2 = Person('#c68642', 'short', '#141010', facial='mustache', build=1.2)
HELLER = Person('#f1c27d', 'gray_short', '#9a9a9a', glasses=True, build=1.15, age=1)
FBI_MAN = Person('#f1c27d', 'short', '#4a3a2a', glasses=True, build=1.1)
FRIEND = Person('#8d5524', 'fade', '#0d0907', facial='goatee', build=1.05)
DJ_AU = Person('#f1c27d', 'long', '#6b4a2a', build=1.0)

O_CUBE = O_(shirt='#111111', jacket='#1d1d1d', pants='#1f2a44', shoes='#111', hat=('cap', '#111'), tag='ICE CUBE', fit='baggy',
            tex={'pants': 'denim'})
O_EAZY = O_(shirt='#111111', pants='#111111', shoes='#fff', hat=('cap', '#111'), tag='EAZY-E', fit='baggy', acc=('shades',))
O_DRE = O_(shirt='#111111', pants='#1d1d1d', shoes='#fff', tag='DR. DRE', fit='baggy')
O_REN = O_(shirt='#2b2b2b', pants='#111111', shoes='#fff', hat=('cap', '#111'), tag='MC REN', fit='baggy')
O_YELLA = O_(shirt='#3d3d3d', pants='#111111', shoes='#fff', tag='DJ YELLA', fit='baggy')
O_COP = O_(shirt='#1d3557', pants='#1d3557', shoes='#111', hat=('police', '#1d3557'), tag='POLICE', collar=True)
O_JUDGE = O_(shirt='#111111', jacket='#0b0b0b', pants='#0b0b0b', shoes='#111', tag='JUDGE DRE', collar=True)
O_SUIT = O_(shirt='#f1faee', jacket='#2b2d42', pants='#2b2d42', shoes='#111', tie='#7a1f2b', collar=True)
O_FRIEND = O_(shirt='#f4a261', pants='#3d5a80', shoes='#fff', collar=True, tex={'pants': 'denim'})
O_DJ = O_(shirt='#ffbe0b', pants='#1d3557', shoes='#fff', tag='TRIPLE J', tex={'pants': 'denim'})


# ------------------------------------------------------------------ helpers
def label(ctx, top, sub, tg, appear, y=820, until=None):
    """Fact label card (reference-style): white bold line + small gold line."""
    if tg < appear or (until is not None and tg > until):
        return
    p = ease_out_back(clamp((tg - appear) / 0.35))
    sz = fit_size(ctx, top, 640, 40)
    w = max(text_w(ctx, top, sz), text_w(ctx, sub, 22) if sub else 0) + 60
    h = 96 if sub else 70
    ctx.save()
    ctx.translate(540, y)
    ctx.scale(p, p)
    fill_rrect(ctx, -w / 2 + 5, -h / 2 + 7, w, h, 10, '#000000', 0.45)
    fill_rrect(ctx, -w / 2, -h / 2, w, h, 10, '#0b0b0b', 0.92)
    rect(ctx, -w / 2, -h / 2, 10, h, RED)
    text(ctx, top, 5, -14 if sub else 0, sz, '#ffffff')
    if sub:
        text(ctx, sub, 5, 26, 22, GOLD)
    ctx.restore()


def stamp(ctx, words, tg, appear, y=640, size=84, red=(-1,), until=None):
    """Big punchline text, chosen word(s) in red (default last)."""
    if tg < appear or (until is not None and tg > until):
        return
    p = ease_out_back(clamp((tg - appear) / 0.3))
    ws = words.split()
    reds = {i % len(ws) for i in red}
    sz = fit_size(ctx, words, 740, size)
    total = sum(text_w(ctx, x, sz) for x in ws) + sz * 0.3 * (len(ws) - 1)
    ctx.save()
    ctx.translate(540, y)
    ctx.scale(p, p)
    x = -total / 2
    for i, wd in enumerate(ws):
        ww = text_w(ctx, wd, sz)
        text(ctx, wd, x + ww / 2, 0, sz, RED if i in reds else '#ffffff', outline='#000000', ow=8, shadow=True)
        x += ww + sz * 0.3
    ctx.restore()


def night_city(ctx, t, y=1150, c='#1b263b', win='#ffd166', seed=3):
    rng = random.Random(seed)
    x = 150
    while x < 940:
        bw = rng.randint(70, 120)
        hh = rng.randint(220, 520)
        rect(ctx, x, y - hh, bw - 6, hh, c)
        for r in range(int(hh // 48)):
            for k in range(int(bw // 34)):
                if rng.random() < 0.35:
                    fill_rrect(ctx, x + 8 + k * 32, y - hh + 14 + r * 48, 16, 22, 2, win, 0.55 + 0.3 * math.sin(t + r + k))
        x += bw


def police_lights(ctx, t, a=0.35):
    on = int(t * 4) % 2
    radial_glow(ctx, 260, 700, 520, '#ff1f3d' if on else '#1f6dff', a)
    radial_glow(ctx, 820, 700, 520, '#1f6dff' if on else '#ff1f3d', a)


def envelope(ctx, x, y, s, t, seal='FBI'):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    fill_rrect(ctx, -170, -110, 340, 220, 10, '#f8f9fa')
    poly(ctx, [(-170, -110), (0, 20), (170, -110)], '#dee2e6')
    fill_ellipse(ctx, 0, 10, 38, 38, '#9d0208')
    text(ctx, seal, 0, 10, 22, '#ffffff')
    ctx.restore()


def letter_page(ctx, x, y, w, h, tg, lines_appear, hi=None):
    fill_rrect(ctx, x - w / 2 + 8, y + 10, w, h, 6, '#000000', 0.35)
    fill_rrect(ctx, x - w / 2, y, w, h, 6, '#fdfaf2')
    text(ctx, 'U.S. DEPARTMENT OF JUSTICE', x, y + 40, 20, '#1d3557')
    text(ctx, 'FEDERAL BUREAU OF INVESTIGATION', x, y + 68, 18, '#1d3557')
    line(ctx, x - w / 2 + 40, y + 92, x + w / 2 - 40, y + 92, 2, '#1d3557')
    n = 9
    for i in range(n):
        p = clamp((tg - lines_appear - i * 0.25) / 0.4)
        ly = y + 130 + i * 40
        if ly > y + h - 30:
            break
        ww = (w - 100) * (0.6 + 0.4 * ((i * 37) % 10) / 10) * p
        if hi is not None and i == hi[0] and tg > hi[1]:
            fill_rrect(ctx, x - w / 2 + 44, ly - 12, (w - 100) * 0.95, 26, 4, '#ffd166', 0.85)
        line(ctx, x - w / 2 + 50, ly, x - w / 2 + 50 + ww, ly, 6, '#6c757d')


def cassette(ctx, x, y, s, t, txt='STRAIGHT OUTTA COMPTON'):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    fill_rrect(ctx, -200, -125, 400, 250, 18, '#1b1b1b')
    fill_rrect(ctx, -170, -100, 340, 120, 8, '#e63946')
    text(ctx, txt, 0, -70, 20, '#ffffff')
    text(ctx, 'N.W.A', 0, -36, 34, '#ffffff')
    for k in (-1, 1):
        ctx.save()
        ctx.translate(k * 80, 60)
        ctx.rotate(t * 3)
        fill_ellipse(ctx, 0, 0, 38, 38, '#f8f9fa')
        for a in range(6):
            ctx.rotate(math.pi / 3)
            rect(ctx, -4, -30, 8, 14, '#1b1b1b')
        ctx.restore()
    fill_rrect(ctx, -110, 100, 220, 22, 6, '#333')
    ctx.restore()


def ban_sign(ctx, x, y, r, tg, appear):
    p = ease_out_back(clamp((tg - appear) / 0.3))
    if p <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(p, p)
    ctx.arc(0, 0, r, 0, 2 * math.pi)
    ctx.set_line_width(r * 0.18)
    col(ctx, RED)
    ctx.stroke()
    line(ctx, -r * 0.7, -r * 0.7, r * 0.7, r * 0.7, r * 0.18, RED, cap=cairo.LINE_CAP_BUTT)
    ctx.restore()


def museum(ctx, x, y, s, c='#e9ecef'):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    poly(ctx, [(-220, -250), (0, -360), (220, -250)], c)
    rect(ctx, -220, -250, 440, 26, c)
    for k in range(5):
        rect(ctx, -190 + k * 90, -220, 30, 200, c)
    rect(ctx, -240, -20, 480, 30, c)
    ctx.restore()


def pyramid(ctx, x, y, s, t):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    poly(ctx, [(-260, 0), (0, -300), (260, 0)], '#bde0fe', 0.85)
    for k in range(1, 6):
        line(ctx, -260 + k * 43, 0 - k * 0, -260 + k * 43 + (260 - (-260 + k * 43)) * 0, 0, 1, '#ffffff', 0)
    for k in range(1, 5):
        yy = -k * 60
        hw = 260 * (1 - k / 5)
        line(ctx, -hw, yy, hw, yy, 3, '#ffffff', 0.7)
    rect(ctx, -320, 0, 640, 60, '#e9ecef')
    rect(ctx, 120, -200, 160, 200, '#dee2e6')
    radial_glow(ctx, 0, -150, 300, '#ffffff', 0.15 + 0.05 * math.sin(t * 2))
    ctx.restore()


def counter(ctx, label_s, n, x, y, size=120, c=None):
    text(ctx, label_s.format(n), x, y, size, c or GOLD, outline='#000', ow=8, shadow=True)


def courtroom_bg(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#4a2c1a'), (1, '#1e120a')])
    for k in range(9):
        rect(ctx, 160 + k * 86, 380, 80, 700, '#5c3a22' if k % 2 else '#53341f')
    fill_ellipse(ctx, 540, 470, 70, 70, '#d4af37')
    fill_ellipse(ctx, 540, 470, 56, 56, '#5c3a22')
    star(ctx, 540, 470, 40, 18, 5, 0, '#d4af37')
    rect(ctx, 0, 1080, W, H - 1080, '#2b1a10')


def bench(ctx, x, y, w=420):
    fill_rrect(ctx, x - w / 2, y, w, 180, 8, '#6f4518')
    rect(ctx, x - w / 2, y, w, 22, '#8b5a2b')
    for k in range(4):
        rect(ctx, x - w / 2 + 30 + k * (w - 60) / 3.3, y + 50, 6, 110, '#5a3714')


# ------------------------------------------------------------------ scenes
# S1 hook: backstage warning -> the stage -> police storm it
def s_hook(ctx, t, tg):
    if tg < 12.9:
        vgrad(ctx, 0, 0, W, H, [(0, '#2b2d42'), (1, '#0b0b0b')])
        for k in range(6):
            rect(ctx, 160 + k * 130, 380, 6, 820, '#3a3d55')
        fill_rrect(ctx, 200, 440, 260, 100, 8, '#111')
        text(ctx, 'BACKSTAGE', 330, 490, 30, GOLD)
        rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
        label(ctx, 'DETROIT', 'SUMMER 1989', tg, 0.3, y=640, until=6.0)
        stamp(ctx, 'N.W.A', tg, 6.1, y=640, size=120, red=(0,), until=7.3)
        if tg > 7.4:
            chip(ctx, 'DO NOT PLAY THAT SONG', 540, 640, tg, 7.4, bg=RED, fg='#fff', size=32)
        draw_person(ctx, COP, O_COP, 300, 1520, 560, 'r', t, 'point' if tg > 7.4 else 'stand', 'angry', talk=tg > 7.4, phase=0.1)
        draw_person(ctx, CUBE, O_CUBE, 620, 1520, 520, 'l', t, 'stand', 'serious', phase=0.3)
        draw_person(ctx, EAZY, O_EAZY, 800, 1520, 480, 'l', t, 'stand', 'serious', phase=0.6)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#10002b'), (1, '#000000')])
        spots(ctx, (330, 540, 750), 1150, 170, t)
        rect(ctx, 140, 1150, 800, 50, '#240046')
        speaker_stack(ctx, 210, 1150, t, 420)
        speaker_stack(ctx, 870, 1150, t, 420)
        mic = tg > 15.5
        for k, (P, O, x) in enumerate(((REN, O_REN, 360), (CUBE, O_CUBE, 540), (EAZY, O_EAZY, 720))):
            draw_person(ctx, P, O, x, 1150, 420, 'front', t, 'mic' if mic else 'stand', 'serious' if not mic else 'talk', talk=mic,
                        phase=k * 0.4)
        if tg > 18.1:
            p = ease(clamp((tg - 18.1) / 1.2))
            draw_person(ctx, COP, O_COP, lerp(60, 250, p), 1150, 440, 'r', t, 'walk' if p < 1 else 'push', 'angry', phase=0.2)
            draw_person(ctx, COP2, O_COP, lerp(1020, 830, p), 1150, 450, 'l', t, 'walk' if p < 1 else 'push', 'angry', phase=0.7)
            police_lights(ctx, t, 0.25)
            stamp(ctx, 'POLICE STORM THE STAGE', tg, 18.3, y=600, size=70, red=(1, 2))
        elif mic:
            stamp(ctx, 'THEY PLAY IT ANYWAY', tg, 15.5, y=600, size=72, red=(-1,))
        crowd_backs(ctx, t, 11, acts=('hands_up', 'cheer'))


# S2 the big question
def s_question(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#14213d'), (1, '#000000')])
    items = [(19.9, 'police'), (21.3, 'fbi'), (23.4, 'museum')]
    for k, (ap, kind) in enumerate(items):
        p = ease_out_back(clamp((tg - ap) / 0.4))
        if p <= 0:
            continue
        x, y = 300 + k * 240, 760
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(p, p)
        if kind == 'police':
            star(ctx, 0, 0, 90, 50, 7, 0, GOLD)
            fill_ellipse(ctx, 0, 0, 40, 40, '#1d3557')
            text(ctx, 'POLICE', 0, 130, 26, '#fff')
        elif kind == 'fbi':
            envelope(ctx, 0, 0, 0.5, t)
            text(ctx, 'FBI LETTER', 0, 130, 26, '#fff')
        else:
            museum(ctx, 0, 70, 0.4)
            text(ctx, 'MUSEUM', 0, 130, 26, '#fff')
        ctx.restore()
    if tg < 26.9:
        stamp(ctx, 'ONE SONG?', tg, 20.7, y=520, size=96, red=(-1,))
    else:
        stamp(ctx, 'BACK ONE YEAR', tg, 26.9, y=520, size=84, red=(-1,))
        for k in range(3):
            x = 420 + k * 120 - ((tg * 200) % 120)
            poly(ctx, [(x, 1050), (x + 60, 1010), (x + 60, 1090)], GOLD, 0.8)
    q = 0.5 + 0.5 * math.sin(t * 4)
    text(ctx, '?', 540, 1150, 200, RED, outline='#000', ow=8, shadow=True) if tg > 24.0 and tg < 26.9 else None


# S3 Torrance 1988: outside the studio
def s_torrance(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1150, [(0, '#ffd6a5'), (1, '#f4a261')])
    rect(ctx, 180, 520, 720, 630, '#cbb59b')
    fill_rrect(ctx, 300, 560, 480, 90, 8, '#2b2d42')
    text(ctx, 'RECORDING STUDIO', 540, 605, 34, '#fff')
    fill_rrect(ctx, 470, 900, 140, 250, 4, '#5a4632')
    for k in range(2):
        fill_rrect(ctx, 240 + k * 420, 720, 180, 130, 4, '#8ecae6', 0.7)
    rect(ctx, 0, 1150, W, H - 1150, '#8d99ae')
    label(ctx, 'TORRANCE, CALIFORNIA', '1988', tg, 30.9, y=430)
    cop_in = tg > 38.0
    hands = tg > 38.6
    for k, (P, O, x) in enumerate(((REN, O_REN, 290 if cop_in else 330), (CUBE, O_CUBE, 460 if cop_in else 520), (EAZY, O_EAZY, 630 if cop_in else 700))):
        draw_person(ctx, P, O, x, 1500, 480, 'front', t, 'hands_up' if hands else ('idle_talk' if k == 1 else 'stand'),
                    'shock' if hands else 'happy', talk=not hands and k == 1, phase=k * 0.5)
    if cop_in:
        p = ease(clamp((tg - 38.0) / 1.0))
        draw_car(ctx, lerp(1300, 820, p), 1290, 420, '#111111', facing=-1, t=t, kind='police', speed=0 if p >= 1 else 1, sirens=True)
        police_lights(ctx, t, 0.2)
        draw_person(ctx, COP, O_COP, 820, 1540, 500, 'l', t, 'point', 'angry', talk=True, phase=0.4)
        chip(ctx, "PER THEIR MANAGER'S BOOK", 540, 770, tg, 38.2, size=24)
    if tg > 43.6:
        stamp(ctx, 'NO REASON GIVEN', tg, 43.6, y=680, size=70, red=(-1,))


# S4 meet Ice Cube
def s_cube(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3a0ca3'), (1, '#10002b')])
    radial_glow(ctx, 540, 900, 520, GOLD, 0.18)
    if tg < 53.2:
        draw_person(ctx, CUBE, O_CUBE, 540, 1700, 1050, 'front', t, 'stand', 'angry' if tg > 51.3 else 'serious', phase=0.2)
        label(ctx, "O'SHEA JACKSON", 'AGE 19', tg, 45.1, y=470, until=49.1)
        label(ctx, 'ICE CUBE', 'YOU KNOW HIM AS', tg, 49.2, y=470)
        if tg > 51.3:
            stamp(ctx, 'FURIOUS', tg, 51.3, y=600, size=90, red=(0,))
    else:
        rect(ctx, 0, 1150, W, H - 1150, '#2b1a10')
        fill_rrect(ctx, 260, 1150, 560, 40, 6, '#6f4518')
        rect(ctx, 300, 1190, 20, 300, '#5a3714')
        rect(ctx, 760, 1190, 20, 300, '#5a3714')
        fill_rrect(ctx, 600, 1110, 160, 44, 3, '#fdfaf2')
        for i in range(4):
            if tg > 53.4 + i * 0.6:
                line(ctx, 612, 1120 + i * 9, 612 + 130 * clamp((tg - 53.4 - i * 0.6) / 0.6), 1120 + i * 9, 3, '#333')
        radial_glow(ctx, 680, 1000, 200, '#ffd166', 0.35)
        draw_person(ctx, CUBE, O_CUBE, 470, 1500, 560, 'r', t, 'write', 'angry', phase=0.3)
        stamp(ctx, 'HE WRITES', tg, 55.1, y=620, size=90, red=(-1,))


# S5 Los Angeles, Operation Hammer
def s_la(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#0b132b'), (1, '#1c2541')])
    night_city(ctx, t, 1150)
    rect(ctx, 0, 1150, W, H - 1150, '#2b2b2b')
    # helicopter + sweeping spotlight
    hx = 540 + 260 * math.sin(t * 0.5)
    ctx.move_to(hx, 470)
    sw = 140 * math.sin(t * 0.9)
    ctx.line_to(hx - 160 + sw, 1150)
    ctx.line_to(hx + 160 + sw, 1150)
    ctx.close_path()
    col(ctx, '#fff3c4', 0.12)
    ctx.fill()
    fill_rrect(ctx, hx - 60, 440, 120, 50, 22, '#111')
    rect(ctx, hx + 50, 455, 90, 10, '#111')
    line(ctx, hx - 110, 432, hx + 110, 432, 5, '#444')
    label(ctx, 'LOS ANGELES', 'LATE 1980s', tg, 56.3, y=640, until=58.3)
    label(ctx, 'OPERATION HAMMER', 'LAUNCHED 1987 · CHIEF DARYL GATES', tg, 58.4, y=640, until=65.4)
    if 65.5 <= tg < 70.1:
        counter(ctx, '{:,}+', int(50000 * clamp((tg - 65.5) / 1.6)), 540, 640, 130)
        text(ctx, 'ARRESTED BY 1990', 540, 760, 40, '#fff', outline='#000', ow=6)
    if tg >= 70.1:
        draw_car(ctx, 700, 1330, 420, '#111111', facing=-1, t=t, kind='police', speed=0, sirens=True)
        police_lights(ctx, t, 0.2)
        P, O = Person('#5a3424', 'fade', '#0d0907'), O_(shirt='#e63946', pants='#1f2a44', shoes='#fff', fit='baggy')
        draw_person(ctx, P, O, 360, 1520, 520, 'front', t, 'hands_up', 'worried', phase=0.2)
        draw_person(ctx, COP2, O_COP, 560, 1540, 540, 'l', t, 'point', 'serious', talk=True, phase=0.5)
        if tg > 74.1:
            stamp(ctx, 'A NORMAL DAY', tg, 74.1, y=640, size=84, red=(-1,))
        else:
            chip(ctx, 'STOPPED. AGAIN.', 540, 640, tg, 70.3, bg=RED, fg='#fff', size=32)


# S6 he almost threw it away (Phoenix)
def s_trash(ctx, t, tg):
    if tg < 81.6:
        vgrad(ctx, 0, 0, W, H, [(0, '#000000'), (1, '#1b1b1b')])
        stamp(ctx, 'THE CRAZY PART', tg, 77.9, y=760, size=96, red=(1, 2))
        if tg > 79.3:
            chip(ctx, 'HE ALMOST THREW IT AWAY', 540, 900, tg, 79.3, bg=RED, fg='#fff', size=32)
        return
    vgrad(ctx, 0, 0, W, 1150, [(0, '#ff7b00'), (1, '#ffb703')])
    fill_ellipse(ctx, 540, 1100, 160, 160, '#ffd166', 0.8)
    for x, hh in ((230, 260), (860, 200)):
        rect(ctx, x - 18, 1150 - hh, 36, hh, '#2d6a4f')
        rect(ctx, x - 60, 1150 - hh * 0.7, 42, 18, '#2d6a4f')
        rect(ctx, x - 60, 1150 - hh * 0.7 - 60, 18, 70, '#2d6a4f')
        rect(ctx, x + 18, 1150 - hh * 0.55, 42, 18, '#2d6a4f')
        rect(ctx, x + 42, 1150 - hh * 0.55 - 50, 18, 60, '#2d6a4f')
    rect(ctx, 0, 1150, W, H - 1150, '#c97b3d')
    label(ctx, 'PHOENIX, ARIZONA', 'VISITING A RAPPER FRIEND', tg, 81.7, y=430)
    # trash can
    fill_rrect(ctx, 640, 1300, 130, 200, 10, '#6c757d')
    fill_rrect(ctx, 625, 1285, 160, 28, 8, '#495057')
    draw_person(ctx, CUBE, O_CUBE, 420, 1520, 520, 'r', t, 'push' if 84.6 < tg < 86 else 'stand', 'worried' if tg > 84.6 else 'serious',
                phase=0.2)
    if tg > 84.6:
        for k in range(3):
            f = clamp((tg - 84.6 - k * 0.15) / 0.9)
            if tg < 89.0:
                px = lerp(500, 690 + k * 10, f)
                py = lerp(1180, 1290, f) - 160 * math.sin(f * math.pi)
            else:
                g = clamp((tg - 89.0 - k * 0.15) / 0.9)
                px = lerp(690, 820, g)
                py = lerp(1290, 1120, g) - 120 * math.sin(g * math.pi)
            ctx.save()
            ctx.translate(px, py)
            ctx.rotate(f * 3 + k)
            fill_rrect(ctx, -26, -34, 52, 68, 3, '#fdfaf2')
            ctx.restore()
    if tg > 89.0:
        draw_person(ctx, FRIEND, O_FRIEND, 860, 1520, 520, 'l', t, 'cheer_one', 'happy', phase=0.4)
        chip(ctx, 'HIS FRIEND PULLS THEM OUT', 540, 620, tg, 89.0, bg=GOLD, fg='#111', size=28)


# S7 Eazy loves it, Dre is nervous
def s_eazy_dre(ctx, t, tg):
    if tg < 95.6:
        vgrad(ctx, 0, 0, W, H, [(0, '#2d6a4f'), (1, '#081c15')])
        rect(ctx, 0, 1150, W, H - 1150, '#1b4332')
        label(ctx, 'BACK HOME', 'COMPTON', tg, 91.6, y=430)
        draw_person(ctx, EAZY, O_EAZY, 540, 1560, 620, 'front', t, 'sign', 'happy' if tg > 93.7 else 'serious', sign_text='LYRICS',
                    phase=0.3)
        if tg > 93.7:
            stamp(ctx, 'EAZY-E LOVES IT', tg, 93.7, y=640, size=80, red=(-1,))
        return
    vgrad(ctx, 0, 0, W, H, [(0, '#495057'), (1, '#212529')])
    rect(ctx, 0, 1150, W, H - 1150, '#343a40')
    draw_person(ctx, DRE, O_DRE, 540, 1540, 600, 'front', t, 'shrug' if tg < 104.9 else 'cheer_one',
                'worried' if tg < 104.9 else 'happy', phase=0.2)
    open_p = ease(clamp((tg - 104.9) / 0.8))
    if 97.5 < tg:
        for k in range(8):
            x = 200 + k * 95
            yy = -open_p * 900
            rect(ctx, x, 380 + yy, 16, 1150, '#adb5bd')
        rect(ctx, 170, 380 - open_p * 900, 740, 20, '#adb5bd')
    label(ctx, 'DR. DRE IS NERVOUS TOO', None, tg, 95.7, y=470, until=97.4)
    label(ctx, 'WEEKENDS IN JAIL', 'OVER TRAFFIC TICKETS', tg, 97.5, y=470, until=104.8)
    if tg > 104.9:
        stamp(ctx, 'DRE IS IN', tg, 105.2, y=640, size=96, red=(-1,))


# S8 the courtroom
def s_court(ctx, t, tg):
    courtroom_bg(ctx, t)
    bench(ctx, 540, 900, 440)
    draw_person(ctx, DRE, O_JUDGE, 540, 960, 420, 'front', t, 'gavel_once' if 135.3 < tg < 136.4 else 'idle_talk',
                'serious', talk=tg < 114.8, phase=0.1, upper_only=True)
    label(ctx, 'JUDGE: DR. DRE', None, tg, 112.7, y=470, until=114.8)
    if tg < 112.7:
        stamp(ctx, "IT'S A COURTROOM", tg, 111.5, y=520, size=74, red=(-1,))
    # defendant: police
    if tg > 114.9:
        draw_person(ctx, COP, O_COP, 300, 1540, 520, 'r', t, 'stand', 'worried' if tg > 135.5 else 'serious', phase=0.3)
        fill_rrect(ctx, 170, 1330, 260, 30, 4, '#6f4518')
        label(ctx, 'ON TRIAL: THE POLICE', None, tg, 115.2, y=470, until=118.0)
    # witness stand
    who = None
    if 118.1 <= tg < 119.6:
        who = (CUBE, O_CUBE, 'ICE CUBE')
    elif 119.6 <= tg < 120.9:
        who = (REN, O_REN, 'MC REN')
    elif 120.9 <= tg < 128.8:
        who = (EAZY, O_EAZY, 'EAZY-E')
    if who:
        draw_person(ctx, who[0], who[1], 780, 1540, 520, 'l', t, 'idle_talk', 'angry', talk=True, phase=0.5)
        fill_rrect(ctx, 650, 1330, 260, 30, 4, '#6f4518')
        label(ctx, 'TESTIFYING', who[2], tg, 118.1, y=470)
    if 122.1 <= tg < 128.8:
        chip(ctx, 'STOPPED · SEARCHED · PUSHED AROUND', 540, 560, tg, 122.1, bg=RED, fg='#fff', size=24)
    if 128.8 <= tg < 132.8:
        # skit cutaway in a frame
        fill_rrect(ctx, 220, 500, 640, 360, 14, '#000')
        ctx.save()
        rrect(ctx, 230, 510, 620, 340, 10)
        ctx.clip()
        vgrad(ctx, 230, 510, 620, 340, [(0, '#0b132b'), (1, '#1c2541')])
        draw_car(ctx, 540, 820, 330, '#111', facing=1, t=t, kind='police', speed=0, sirens=True)
        police_lights(ctx, t, 0.2)
        ctx.restore()
        chip(ctx, 'SKIT: A STOP GONE WRONG', 540, 900, tg, 128.8, size=26)
    if 132.8 <= tg < 135.5:
        for k in range(6):
            P, O = crowd_person(random.Random(70 + k))
            draw_person(ctx, P, O, 640 + (k % 3) * 100, 1300 + (k // 3) * 80, 300, 'l', t, 'stand', 'serious', phase=k, upper_only=True)
        label(ctx, 'THE VERDICT', None, tg, 132.9, y=470)
    if tg >= 135.5:
        stamp(ctx, 'GUILTY', tg, 135.5, y=800, size=130, red=(0,))


# S9 the studio + the title
def s_studio(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#1b263b'), (1, '#0d0d0d')])
    fill_rrect(ctx, 180, 420, 720, 330, 14, '#415a77', 0.5)
    fill_rrect(ctx, 160, 1150, 760, 110, 10, '#2b2d42')
    for k in range(24):
        h_ = 20 + 30 * abs(math.sin(t * 4 + k * 0.6))
        rect(ctx, 180 + k * 31, 1230 - h_, 14, h_, '#06d6a0' if k % 3 else '#ffd166')
    draw_person(ctx, DRE, O_DRE, 380, 1150, 460, 'r', t, 'desk', 'happy', phase=0.2)
    draw_person(ctx, YELLA, O_YELLA, 700, 1150, 440, 'l', t, 'desk', 'happy', phase=0.6)
    rect(ctx, 0, 1260, W, H - 1260, '#1a1a1a')
    if tg < 145.3:
        label(ctx, 'PRODUCED BY', 'DR. DRE & DJ YELLA', tg, 136.7, y=470, until=139.0)
        if tg > 139.1:
            chip(ctx, '≈ 6 WEEKS', 360, 600, tg, 139.1, bg=GOLD, fg='#111', size=34)
            chip(ctx, '≈ $12,000', 720, 600, tg, 140.6, bg=GOLD, fg='#111', size=34)
            label(ctx, 'THE WHOLE ALBUM', 'PER DR. DRE', tg, 139.3, y=470)
    else:
        fill_rrect(ctx, 190, 400, 700, 200, 16, '#000', 0.9)
        ctx.save(); ctx.translate(0, -80)
        text(ctx, 'F', 300, 580, 110, '#fff')
        bar = ease(clamp((tg - 146.3) / 0.4))
        fill_rrect(ctx, 350, 535, 230 * bar + 1, 90, 8, RED)
        if bar >= 1:
            text(ctx, 'BEEP', 465, 580, 40, '#fff')
        text(ctx, 'THA', 650, 560, 50, '#fff')
        text(ctx, 'POLICE', 760, 620, 50, GOLD)
        ctx.restore()
        label(ctx, "WE CAN'T SAY IT ON HERE", None, tg, 146.3, y=640)


# S10 no radio, MTV ban, spreads anyway
def s_spread(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3a0ca3'), (1, '#0b0b0b')])
    if tg < 160.0:
        cassette(ctx, 540, 1050, 1.1, t)
        label(ctx, 'STRAIGHT OUTTA COMPTON', 'THE ALBUM', tg, 150.1, y=470, until=152.7)
        if tg > 152.8:
            fill_rrect(ctx, 220, 520, 260, 170, 14, '#6c757d')
            fill_ellipse(ctx, 300, 605, 50, 50, '#343a40')
            text(ctx, 'RADIO', 410, 580, 26, '#fff')
            ban_sign(ctx, 350, 605, 110, tg, 152.9)
        if tg > 154.5:
            fill_rrect(ctx, 600, 510, 280, 190, 10, '#222')
            fill_rrect(ctx, 618, 528, 244, 154, 6, '#4361ee')
            text(ctx, 'MTV', 740, 605, 44, '#fff')
            ban_sign(ctx, 740, 605, 110, tg, 154.7)
        if tg > 157.2:
            chip(ctx, 'NO RADIO HIT · NO BIG ADS', 540, 790, tg, 157.2, bg=RED, fg='#fff', size=28)
    else:
        rect(ctx, 0, 1150, W, H - 1150, '#2b2b2b')
        night_city(ctx, t, 1150, seed=9)
        draw_car(ctx, 300, 1400, 360, '#7209b7', facing=1, t=t, kind='cadillac', speed=0)
        draw_car(ctx, 790, 1400, 360, '#f72585', facing=-1, t=t, kind='sedan', speed=0)
        for k in range(3):
            f = ((tg - 160) * 0.7 + k / 3) % 1
            x = lerp(380, 700, f)
            y = 1180 - 180 * math.sin(f * math.pi)
            ctx.save()
            ctx.translate(x, y)
            ctx.rotate(f * 6)
            cassette(ctx, 0, 0, 0.18, t)
            ctx.restore()
        stamp(ctx, 'HAND TO HAND', tg, 161.3, y=520, size=70, red=(-1,), until=165.8)
        if tg > 165.9:
            stamp(ctx, 'NOT A FAN', tg, 165.9, y=520, size=80, red=(1, 2))


# S11 the FBI letter arrives
def s_letter(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#1d3557'), (1, '#0b0b0b')])
    radial_glow(ctx, 540, 900, 600, '#ffd166', 0.12)
    rect(ctx, 0, 1260, W, H - 1260, '#3d2b1f')
    if tg < 175.1:
        p = ease(clamp((tg - 168.2) / 1.5))
        envelope(ctx, 540, lerp(-200, 900, p), 1.2, t)
        label(ctx, 'AUGUST 1989', "TO THE GROUP'S RECORD COMPANY", tg, 170.4, y=470)
        return
    letter_page(ctx, 540, 520, 600, 560, tg, 175.3, hi=(2, 179.2))
    label(ctx, 'MILT AHLERICH', 'FBI ASSISTANT DIRECTOR', tg, 175.2, y=1180, until=179.1)
    if 179.2 <= tg < 185.9:
        fill_rrect(ctx, 190, 1110, 700, 140, 12, '#fdfaf2')
        text(ctx, '"ADVOCATING VIOLENCE AND', 540, 1155, 30, '#111')
        text(ctx, 'ASSAULT IS WRONG"', 540, 1200, 30, RED)
    if tg >= 185.9:
        label(ctx, '78 OFFICERS KILLED', 'IN THE LINE OF DUTY · 1988', tg, 185.9, y=1180)


# S12 the song is never named / think about that / Heller
def s_think(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#0b0b0b'), (1, '#1d3557')])
    if tg < 196.8:
        letter_page(ctx, 540, 480, 560, 520, tg, 188.0)
        if tg > 190.9:
            fill_rrect(ctx, 300, 1040, 480, 90, 10, '#000', 0.9)
            text(ctx, 'SONG NAME: ???', 540, 1085, 38, GOLD)
        if tg > 193.1:
            label(ctx, 'LATER CONFIRMED', 'HE MEANT THAT SONG', tg, 193.1, y=1220)
    elif tg < 202.1:
        stamp(ctx, 'THE FBI', tg, 197.5, y=560, size=96, red=(-1,))
        stamp(ctx, 'A RAP GROUP', tg, 198.5, y=720, size=80, red=(-1,))
        stamp(ctx, 'A SONG', tg, 200.4, y=880, size=96, red=(-1,))
    else:
        rect(ctx, 0, 1150, W, H - 1150, '#3d2b1f')
        fill_rrect(ctx, 240, 1100, 600, 50, 6, '#6f4518')
        draw_person(ctx, HELLER, O_SUIT, 540, 1540, 620, 'front', t, 'idle_talk', 'serious', talk=tg < 207.2, phase=0.2)
        label(ctx, 'JERRY HELLER', 'N.W.A MANAGER', tg, 202.2, y=470)
        if tg < 207.2:
            chip(ctx, 'HIS CLAIM: "ONE ANGRY OFFICIAL"', 540, 600, tg, 203.0, bg=GOLD, fg='#111', size=26)
        else:
            stamp(ctx, 'IT SPREAD', tg, 207.2, y=620, size=90, red=(-1,))


# S13 tour pressure
def s_tour(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#1b263b'), (1, '#0b0b0b')])
    fill_rrect(ctx, 200, 500, 680, 420, 60, '#415a77')
    cities = [(300, 620, 'LA'), (700, 600, 'DETROIT'), (520, 760, 'TOUR'), (780, 780, 'EAST'), (380, 820, 'SOUTH')]
    for k, (x, y, n) in enumerate(cities):
        if tg > 210.4 + k * 0.5:
            fill_ellipse(ctx, x, y, 14, 14, RED if n == 'DETROIT' else GOLD)
            text(ctx, n, x, y + 34, 20, '#fff')
    if tg < 214.4:
        label(ctx, 'NO POLICE SECURITY', 'IN SOME CITIES', tg, 210.4, y=1080)
    elif tg < 216.5:
        label(ctx, 'SOME VENUES SAY NO', None, tg, 214.4, y=1080)
    elif tg < 221.4:
        fill_rrect(ctx, 220, 1000, 640, 170, 14, '#fdfaf2')
        text(ctx, 'TOUR RULE #1', 540, 1045, 30, '#111')
        text(ctx, 'DO NOT PLAY THAT SONG', 540, 1110, 40, RED)
    else:
        stamp(ctx, 'BACK TO DETROIT', tg, 221.4, y=1100, size=84, red=(-1,))


# S14 Detroit: the show is shut down
def s_detroit(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#10002b'), (1, '#000000')])
    spots(ctx, (330, 540, 750), 1150, 170, t)
    rect(ctx, 140, 1150, 800, 50, '#240046')
    label(ctx, 'JOE LOUIS ARENA', 'DETROIT · 1989', tg, 223.7, y=470, until=229.3)
    sing = tg > 226.4
    for k, (P, O, x) in enumerate(((REN, O_REN, 360), (CUBE, O_CUBE, 540), (EAZY, O_EAZY, 720))):
        act = 'mic' if sing and tg < 229.4 else ('flinch' if tg > 232.5 else 'stand')
        draw_person(ctx, P, O, x, 1150, 420, 'front', t, act, 'talk' if act == 'mic' else 'shock', talk=act == 'mic', phase=k * 0.4)
    if tg > 229.4:
        p = ease(clamp((tg - 229.4) / 1.0))
        draw_person(ctx, COP, O_COP, lerp(40, 230, p), 1150, 440, 'r', t, 'walk' if p < 1 else 'push', 'angry', phase=0.2)
        draw_person(ctx, COP2, O_COP, lerp(1040, 850, p), 1150, 450, 'l', t, 'walk' if p < 1 else 'push', 'angry', phase=0.6)
        police_lights(ctx, t, 0.25)
        if tg < 232.5:
            stamp(ctx, 'SHOW SHUT DOWN', tg, 230.9, y=520, size=76, red=(-1,))
    if tg > 232.5:
        for k in range(4):
            f = ((tg - 232.5) * 1.3 + k * 0.27) % 1
            if f < 0.25:
                star(ctx, 250 + k * 190, 700 + (k % 2) * 120, 70 * (1 - f * 2), 30, 10, k, '#ffd166', 1 - f * 3)
        stamp(ctx, 'BANG!', tg, 232.6, y=520, size=110, red=(0,), until=235.0)
        if tg > 235.1:
            chip(ctx, 'PROMOTER: "FIRECRACKERS"', 540, 520, tg, 235.1, bg=GOLD, fg='#111', size=30)
    crowd_backs(ctx, t, 12, acts=('hands_up', 'cheer'))


# S15 the hotel lobby + aftermath
def s_hotel(ctx, t, tg):
    if tg < 241.0:
        vgrad(ctx, 0, 0, W, H, [(0, '#03045e'), (1, '#000814')])
        rect(ctx, 220, 420, 640, 730, '#495057')
        for r in range(7):
            for c in range(5):
                fill_rrect(ctx, 250 + c * 122, 450 + r * 95, 70, 60, 3, '#ffd166' if (r + c) % 4 == 0 else '#212529')
        fill_rrect(ctx, 400, 1010, 280, 140, 6, '#ffd166', 0.8)
        fill_rrect(ctx, 380, 980, 320, 40, 6, '#9d0208')
        text(ctx, 'HOTEL', 540, 1000, 26, '#fff')
        rect(ctx, 0, 1150, W, H - 1150, '#212529')
        for k, (P, O, x) in enumerate(((REN, O_REN, 330), (CUBE, O_CUBE, 540), (EAZY, O_EAZY, 750))):
            draw_person(ctx, P, O, x - 40 * clamp((tg - 238.3) / 2), 1540, 460, 'back', t, 'walk', 'serious', phase=k * 0.3)
        label(ctx, 'BACK TO THE HOTEL', None, tg, 238.4, y=640)
        return
    vgrad(ctx, 0, 0, W, H, [(0, '#e9d8a6'), (1, '#94d2bd')])
    rect(ctx, 0, 1150, W, H - 1150, '#ae2012')
    fill_rrect(ctx, 300, 980, 480, 170, 8, '#6f4518')
    text(ctx, 'LOBBY', 540, 1040, 30, '#fff')
    if tg < 247.5:
        draw_person(ctx, COP, O_COP, 330, 1540, 540, 'r', t, 'guard', 'serious', phase=0.2)
        draw_person(ctx, COP2, O_COP, 750, 1540, 560, 'l', t, 'guard', 'serious', phase=0.6)
        chip(ctx, 'POLICE ARE WAITING', 540, 520, tg, 241.0, bg=RED, fg='#fff', size=30)
        label(ctx, 'DETAINED', 'NEVER CHARGED', tg, 244.6, y=680)
    elif tg < 253.1:
        fill_rrect(ctx, 330, 470, 420, 400, 16, '#fdfaf2')
        rect(ctx, 330, 470, 420, 90, RED)
        text(ctx, '1989', 540, 515, 44, '#fff')
        text(ctx, '?', 540, 720, 200, RED)
        label(ctx, 'EXACT DATE', 'SOURCES DISAGREE', tg, 247.6, y=960)
    else:
        for k in range(3):
            p = ease_out_back(clamp((tg - 253.1 - k * 0.5) / 0.4))
            if p <= 0:
                continue
            ctx.save()
            ctx.translate(540 + (k - 1) * 60, 640 + k * 90)
            ctx.rotate((k - 1) * 0.08)
            ctx.scale(p, p)
            fill_rrect(ctx, -300, -150, 600, 300, 4, '#fdfaf2')
            text(ctx, ['RAP GROUP vs POLICE', 'N.W.A IN DETROIT', 'MOST TALKED ABOUT'][k], 0, -90, 36, '#111')
            for i in range(4):
                line(ctx, -250, -20 + i * 40, 250, -20 + i * 40, 6, '#adb5bd')
            ctx.restore()


# S16 it backfired: platinum
def s_platinum(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#212529'), (1, '#000000')])
    if tg < 266.7:
        stamp(ctx, 'THE TWIST', tg, 257.7, y=520, size=100, red=(-1,), until=261.7)
        if tg > 259.5:
            chip(ctx, 'THE PRESSURE BACKFIRED', 540, 640, tg, 259.5, bg=RED, fg='#fff', size=30)
        for k, s in enumerate(('WARNING', 'BAN', 'HEADLINE')):
            ap = 261.8 + k * 0.9
            if tg > ap:
                chip(ctx, s, 540, 780 + k * 90, tg, ap, size=34)
        if tg > 264.5:
            stamp(ctx, '= FREE PROMO', tg, 264.6, y=1100, size=80, red=(1, 2))
        return
    radial_glow(ctx, 540, 900, 520, '#e5e5e5', 0.25)
    fill_rrect(ctx, 290, 560, 500, 620, 14, '#111')
    rrect(ctx, 290, 560, 500, 620, 14)
    ctx.set_line_width(8)
    col(ctx, '#c0c0c0')
    ctx.stroke()
    vinyl45(ctx, 540, 820, 170, t * 0.6, label='#c0c0c0', txt='')
    text(ctx, 'PLATINUM', 540, 1090, 44, '#e5e5e5')
    label(ctx, 'JULY 1989', 'STRAIGHT OUTTA COMPTON', tg, 266.8, y=470, until=270.9)
    if tg > 271.0:
        counter(ctx, '{:,}', int(1000000 * clamp((tg - 271.0) / 1.2)), 540, 470, 96)
        if tg > 273.2:
            chip(ctx, 'ALMOST NO RADIO PLAY', 540, 1260, tg, 273.2, bg=RED, fg='#fff', size=28)
    if tg > 275.3:
        label(ctx, 'FIRST GANGSTA RAP ALBUM', 'TO GO PLATINUM', tg, 275.3, y=1380 - 100)


# S17 Triple J, Australia
def s_triplej(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#ffbe0b'), (1, '#fb5607')])
    if tg < 287.5:
        poly(ctx, [(330, 560), (520, 500), (700, 540), (790, 680), (760, 860), (600, 920), (420, 880), (300, 760)], '#2d6a4f')
        fill_ellipse(ctx, 700, 960, 30, 20, '#2d6a4f')
        label(ctx, 'AUSTRALIA', 'YOUTH RADIO: TRIPLE J', tg, 281.9, y=1080)
        if tg < 281.9:
            stamp(ctx, 'AROUND THE WORLD', tg, 279.0, y=1080, size=70, red=(-1,))
        return
    rect(ctx, 0, 1150, W, H - 1150, '#3d2b1f')
    fill_rrect(ctx, 200, 420, 680, 300, 14, '#1b263b')
    text(ctx, 'ON AIR', 540, 480, 40, RED if int(t * 2) % 2 else '#6c757d')
    if tg < 290.5:
        draw_person(ctx, DJ_AU, O_DJ, 540, 1540, 560, 'front', t, 'desk', 'happy', phase=0.2)
        label(ctx, 'REPORTEDLY', 'THE ONLY STATION PLAYING IT', tg, 287.6, y=800)
    elif tg < 294.1:
        for k, x in enumerate((330, 540, 750)):
            draw_person(ctx, DJ_AU if k == 1 else crowd_person(random.Random(k + 5))[0], O_DJ, x, 1540, 500, 'front', t, 'sign',
                        'angry', sign_text='STRIKE', phase=k * 0.4)
        label(ctx, 'BANNED', 'STAFF GO ON STRIKE', tg, 290.6, y=800)
    else:
        draw_person(ctx, DJ_AU, O_DJ, 540, 1540, 560, 'front', t, 'cheer', 'cheer', phase=0.2)
        n = int(1 + 81 * clamp((tg - 294.6) / 4.5))
        counter(ctx, '× {}', n, 540, 600, 130)
        label(ctx, '"EXPRESS YOURSELF"', 'IN A ROW', tg, 294.2, y=800)


# S18 Ice Cube walks away
def s_cube_leaves(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#343a40'), (1, '#0b0b0b')])
    rect(ctx, 0, 1150, W, H - 1150, '#212529')
    p = ease(clamp((tg - 309.4) / 2.5))
    for k, (P, O, x) in enumerate(((DRE, O_DRE, 260), (EAZY, O_EAZY, 420), (REN, O_REN, 580))):
        draw_person(ctx, P, O, x, 1540, 480, 'r', t, 'stand', 'serious', phase=k * 0.4)
    draw_person(ctx, CUBE, O_CUBE, lerp(780, 1180, p), 1540, 500, 'r' if p > 0 else 'l', t, 'walk' if 0 < p < 1 else 'stand',
                'serious', phase=0.2, alpha=1 - 0.6 * p)
    if tg < 303.9:
        stamp(ctx, 'FALLING APART', tg, 300.6, y=600, size=84, red=(-1,))
    elif tg < 309.4:
        label(ctx, 'ICE CUBE WROTE', 'ALMOST HALF THE LYRICS', tg, 303.9, y=520)
        if tg > 306.8:
            chip(ctx, '$ FAIR SHARE ?', 540, 680, tg, 306.8, bg=GOLD, fg='#111', size=34)
    else:
        label(ctx, 'LATE 1989', 'ICE CUBE WALKS AWAY', tg, 309.4, y=520)


# S19 1991-1992
def s_1991(ctx, t, tg):
    if tg < 324.8:
        vgrad(ctx, 0, 0, W, H, [(0, '#0b132b'), (1, '#000000')])
        night_city(ctx, t, 1150, c='#14213d', seed=5)
        rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
        police_lights(ctx, t, 0.22)
        # camcorder viewfinder
        ctx.save()
        ctx.set_line_width(6)
        col(ctx, '#ffffff', 0.85)
        for sx, sy in ((200, 460), (880, 460), (200, 1300), (880, 1300)):
            dx = 60 if sx < 540 else -60
            dy = 60 if sy < 900 else -60
            ctx.move_to(sx, sy + dy)
            ctx.line_to(sx, sy)
            ctx.line_to(sx + dx, sy)
        ctx.stroke()
        ctx.restore()
        if int(t * 2) % 2:
            fill_ellipse(ctx, 250, 510, 14, 14, RED)
        text(ctx, 'REC', 310, 510, 30, '#fff')
        label(ctx, 'MARCH 1991', 'LOS ANGELES', tg, 315.0, y=640, until=317.9)
        label(ctx, 'RODNEY KING', 'BEATEN BY LAPD OFFICERS · CAUGHT ON VIDEO', tg, 318.0, y=640)
        return
    if tg < 330.0:
        vgrad(ctx, 0, 0, W, H, [(0, '#f8f9fa'), (1, '#adb5bd')])
        if tg < 326.8:
            for k in range(3):
                fill_rrect(ctx, 200 + k * 240, 600, 200, 150, 10, '#222')
                fill_rrect(ctx, 212 + k * 240, 612, 176, 126, 6, '#4361ee')
                text(ctx, 'NEWS', 300 + k * 240, 675, 26, '#fff')
            label(ctx, 'THE WHOLE WORLD SEES IT', None, tg, 324.9, y=900)
        else:
            museum(ctx, 540, 1000, 1.1, '#dee2e6')
            label(ctx, 'OFFICERS ACQUITTED', '1992', tg, 326.9, y=470)
        rect(ctx, 0, 1150, W, H - 1150, '#6c757d')
        return
    vgrad(ctx, 0, 0, W, H, [(0, '#370617'), (1, '#03071e')])
    for k in range(5):
        f = (t * 0.2 + k / 5) % 1
        fill_ellipse(ctx, 250 + k * 150, 900 - f * 400, 90 + f * 80, 70 + f * 60, '#495057', 0.5 * (1 - f))
    night_city(ctx, t, 1150, c='#1a0a0a', win='#ff7b00', seed=7)
    for k in range(4):
        radial_glow(ctx, 230 + k * 210, 1120, 160, '#ff7b00', 0.35 + 0.15 * math.sin(t * 6 + k))
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    label(ctx, 'LOS ANGELES', 'RIOTS · 1992', tg, 330.1, y=470, until=333.5)
    if tg > 333.6:
        stamp(ctx, 'THEY TOLD YOU', tg, 336.6, y=600, size=96, red=(-1,))
        if tg < 336.6:
            chip(ctx, 'A SONG FROM 3 YEARS EARLIER', 540, 600, tg, 333.7, bg=GOLD, fg='#111', size=28)


# S20 legacy part 1
def s_legacy1(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#240046'), (1, '#0b0b0b')])
    if tg < 345.6:
        stamp(ctx, 'IT NEVER WENT AWAY', tg, 338.4, y=520, size=74, red=(-1,), until=340.2)
        if tg > 340.3:
            fill_rrect(ctx, 330, 640, 420, 300, 10, '#111')
            for k in range(6):
                poly(ctx, [(330 + k * 70, 600), (370 + k * 70, 600), (330 + k * 70 + 30, 640), (330 + k * 70 - 10, 640)],
                     '#fff' if k % 2 else '#111')
            rect(ctx, 330, 600, 420, 40, '#111', 0.0)
            text(ctx, 'THE MOVIE', 540, 790, 44, '#fff')
            label(ctx, '2015', 'STRAIGHT OUTTA COMPTON · THE FILM', tg, 340.4, y=1080)
    elif tg < 349.2:
        for k in range(3):
            vinyl45(ctx, 330 + k * 210, 800, 95, t * 0.6 + k, label='#c0c0c0', txt='')
        label(ctx, '3× PLATINUM', 'SAME YEAR · 2015', tg, 345.7, y=1080)
    elif tg < 354.1:
        pyramid(ctx, 540, 1000, 1.1, t)
        label(ctx, '2016', 'ROCK AND ROLL HALL OF FAME', tg, 349.3, y=470)
    else:
        fill_rrect(ctx, 440, 900, 200, 110, 10, '#6f4518')
        line(ctx, 540, 900, 600, 680, 18, '#d4af37')
        poly(ctx, [(600, 680), (760, 520), (820, 640)], '#d4af37')
        label(ctx, 'GRAMMY HALL OF FAME', 'FIRST RAP ALBUM · 2016', tg, 354.2, y=470)


# S21 legacy part 2
def s_legacy2(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#0b132b'), (1, '#000000')])
    if tg < 366.8:
        fill_ellipse(ctx, 540, 760, 170, 120, '#e9ecef')
        rect(ctx, 520, 600, 40, 60, '#e9ecef')
        rect(ctx, 260, 860, 560, 40, '#e9ecef')
        for k in range(6):
            rect(ctx, 290 + k * 90, 900, 30, 220, '#e9ecef')
        rect(ctx, 240, 1120, 600, 40, '#e9ecef')
        label(ctx, 'LIBRARY OF CONGRESS', 'NATIONAL RECORDING REGISTRY · 2017', tg, 359.7, y=470)
        if tg > 363:
            chip(ctx, 'PRESERVED FOREVER', 540, 1260, tg, 363.0, bg=GOLD, fg='#111', size=30)
    elif tg < 374.5:
        rect(ctx, 220, 1150, 640, 6, '#adb5bd')
        hs = [80, 90, 85, 95, 340]
        for k, h in enumerate(hs):
            p = clamp((tg - 367.0 - k * 0.3) / 0.6)
            fill_rrect(ctx, 250 + k * 120, 1150 - h * p * 1.5, 80, h * p * 1.5, 6, RED if k == 4 else '#4361ee')
        counter(ctx, '+{}%', int(270 * clamp((tg - 368.5) / 1.5)), 540, 470, 120)
        label(ctx, 'STREAMS · 2020', 'DURING PROTESTS ACROSS AMERICA', tg, 367.0, y=600)
    else:
        fill_rrect(ctx, 290, 520, 500, 640, 10, '#fdfaf2')
        text(ctx, 'ROLLING STONE', 540, 600, 44, RED)
        for k in range(8):
            line(ctx, 340, 690 + k * 50, 740, 690 + k * 50, 8, '#adb5bd')
        label(ctx, 'GREATEST PROTEST SONGS', 'OF ALL TIME', tg, 374.6, y=1260)


# S22 the letter in the museum
def s_museum(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#1b1b1b'), (1, '#000000')])
    rect(ctx, 0, 1150, W, H - 1150, '#3a3a3a')
    if tg < 382.9:
        stamp(ctx, 'REMEMBER THE LETTER?', tg, 379.8, y=640, size=74, red=(-1,), until=381.0)
        if tg > 381.1:
            stamp(ctx, 'THE STRANGEST PART', tg, 381.1, y=640, size=78, red=(-1,))
        return
    ctx.move_to(540, 380)
    ctx.line_to(330, 1150)
    ctx.line_to(750, 1150)
    ctx.close_path()
    col(ctx, '#fff3c4', 0.12)
    ctx.fill()
    fill_rrect(ctx, 360, 520, 360, 460, 8, '#d4af37')
    letter_page(ctx, 540, 545, 310, 410, tg, 383.0)
    fill_rrect(ctx, 460, 1010, 160, 50, 4, '#212529')
    text(ctx, 'FBI 1989', 540, 1035, 22, GOLD)
    if tg < 387.1:
        label(ctx, 'IT NEVER DISAPPEARED', None, tg, 383.0, y=1250)
    elif tg < 391.3:
        label(ctx, 'ROCK AND ROLL HALL OF FAME', 'CLEVELAND · ON DISPLAY', tg, 387.2, y=1250)
    else:
        label(ctx, 'THE SAME MUSEUM', 'THAT HONORS N.W.A', tg, 391.4, y=1250)


# S23 mirror ending
def s_mirror(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#000000'), (1, '#14213d')])
    rows = [(394.6, 'POLICE: DON\'T PLAY IT', 520), (396.5, 'FBI: STOP IT', 700), (399.9, 'MUSEUM: HONOR IT', 880)]
    for ap, s, y in rows:
        stamp(ctx, s, tg, ap, y=y, size=56, red=(0,))
    if tg > 401.5:
        chip(ctx, 'THE GROUP IT TRIED TO SILENCE', 540, 1060, tg, 401.5, bg=GOLD, fg='#111', size=28)


# S24 outro
def s_outro(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#22223b'), (1, '#0b0b0b')])
    night_city(ctx, t, 1830, c='#22223b', seed=11)
    cassette(ctx, 540, 1250, 0.8, t)
    outro_lines(ctx, t, GOLD, RED)


SLIDES = [
    dict(name='01_detroit_hook', title='DETROIT, 1989', start=0.0, end=20.7, fn=s_hook, trivia=True),
    dict(name='02_one_song', title='ONE SONG', start=20.7, end=30.8, fn=s_question),
    dict(name='03_torrance', title='TORRANCE, 1988', start=30.8, end=45.0, fn=s_torrance),
    dict(name='04_ice_cube', title='ICE CUBE', start=45.0, end=56.2, fn=s_cube),
    dict(name='05_los_angeles', title='L.A. BACK THEN', start=56.2, end=77.8, fn=s_la),
    dict(name='06_the_trash', title='ALMOST GONE', start=77.8, end=91.5, fn=s_trash),
    dict(name='07_eazy_and_dre', title='EAZY & DRE', start=91.5, end=108.2, fn=s_eazy_dre),
    dict(name='08_the_courtroom', title='THE COURTROOM', start=108.2, end=136.6, fn=s_court),
    dict(name='09_the_studio', title='THE STUDIO', start=136.6, end=150.0, fn=s_studio),
    dict(name='10_no_radio', title='NO RADIO', start=150.0, end=168.0, fn=s_spread),
    dict(name='11_fbi_letter', title='THE FBI LETTER', start=168.0, end=190.8, fn=s_letter),
    dict(name='12_think_about_it', title='THINK ABOUT IT', start=190.8, end=210.3, fn=s_think),
    dict(name='13_the_tour', title='THE TOUR', start=210.3, end=223.6, fn=s_tour),
    dict(name='14_joe_louis_arena', title='JOE LOUIS ARENA', start=223.6, end=238.3, fn=s_detroit),
    dict(name='15_the_hotel', title='THE HOTEL', start=238.3, end=257.6, fn=s_hotel),
    dict(name='16_platinum', title='THE TWIST', start=257.6, end=278.9, fn=s_platinum),
    dict(name='17_triple_j', title='TRIPLE J', start=278.9, end=300.5, fn=s_triplej),
    dict(name='18_cube_leaves', title='THE SPLIT', start=300.5, end=314.9, fn=s_cube_leaves),
    dict(name='19_1991', title='1991 – 1992', start=314.9, end=338.3, fn=s_1991),
    dict(name='20_legacy', title='THE LEGACY', start=338.3, end=359.6, fn=s_legacy1),
    dict(name='21_forever', title='FOREVER', start=359.6, end=379.7, fn=s_legacy2),
    dict(name='22_the_museum', title='THE MUSEUM', start=379.7, end=394.5, fn=s_museum),
    dict(name='23_full_circle', title='FULL CIRCLE', start=394.5, end=405.0, fn=s_mirror),
    dict(name='24_stay_tuned', title='STAY TUNED', start=405.0, end=408.48, fn=s_outro),
]
