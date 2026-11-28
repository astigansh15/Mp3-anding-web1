"""Scenes for: content Proof (Eminem's best friend) death and tribute song."""
import random
from engine import *

PREFIX = 'gangstashorts_proof'
# theme: army green ("soldier") + gold + black
THEME.update(gold='#e0b93f', red='#6b7f3a', black='#0b0d08')


def O_(**kw):
    ex = {k: kw.pop(k) for k in ('tex', 'heels', 'hood', 'hood_up', 'acc', 'fit') if k in kw}
    o = outfit(**kw)
    o.update({'tex': {}, 'acc': (), 'fit': 'baggy'})
    o.update(ex)
    return o


# Proof: dark brown skin, short black hair, full beard, heavier build, signature fitted cap / beanie
PROOF = Person('#5a3424', 'buzz', '#0d0907', facial='beard', beard_color='#120c08', build=1.3)
PROOF_TEEN = Person('#5a3424', 'buzz', '#0d0907', facial=None, build=1.2)
# Eminem: era-accurate dark brown short hair (no blond in these years)
EMINEM = Person('#f0c8a8', 'buzz', '#5a3b22', facial='stubble', beard_color='#6b4a2b', eye='#3a6ea5', build=1.05)
EMINEM_TEEN = Person('#f0c8a8', 'short', '#6b4a2b', facial=None, eye='#3a6ea5', build=0.95)

O_PROOF_TEEN = O_(shirt='#2a6f97', pants='#2f4a72', shoes='#ffffff', sole='#c1121f', tag='PROOF', hat=('cap_back', '#111'),
                  tex={'pants': 'denim'})
O_EM_TEEN = O_(shirt='#e9e9e9', pants='#3a5a8a', shoes='#ffffff', tag='EMINEM', tex={'pants': 'denim'})
O_PROOF_SHOP = O_(shirt='#3a5a40', jacket='#1d1d1d', pants='#2f4a72', shoes='#e0b93f', chain='gold', pendant='PROOF',
                  hat=('beanie', '#111'), tex={'jacket': 'leather', 'pants': 'denim'})
O_EM_SHOP = O_(shirt='#8d939b', pants='#2f4a72', shoes='#ffffff', tag='EMINEM', sleeves='long',
               tex={'shirt': 'hoodie', 'pants': 'denim'}, hood=True)
O_PROOF_D12 = O_(shirt='#e0b93f', pants='#1d1d1d', shoes='#111', chain='gold', pendant='PROOF', hat=('cap_tilt', '#1d3557'))
O_EM_D12 = O_(shirt='#111111', pants='#2f4a72', shoes='#ffffff', chain='silver', pendant='EMINEM', hat=('cap_back', '#6b7f3a'),
              tex={'pants': 'denim'})
O_PROOF_TUX = O_(shirt='#ffffff', jacket='#111111', pants='#111111', shoes='#111', tie='#111', tag='PROOF', tex={'jacket': 'wool'})
O_EM_TUX = O_(shirt='#ffffff', jacket='#111111', pants='#111111', shoes='#111', tie='#111', tag='EMINEM', tex={'jacket': 'wool'})
O_PROOF_SET = O_(shirt='#7a1f1f', jacket='#2b2b2b', pants='#1d1d1d', shoes='#111', chain='gold', pendant='PROOF',
                 hat=('beanie', '#2b2b2b'), tex={'jacket': 'leather'})
O_EM_SET = O_(shirt='#111111', jacket='#3d405b', pants='#1d1d1d', shoes='#e5e5e5', tag='EMINEM', sleeves='long',
              tex={'shirt': 'hoodie'}, hood=True)
O_EM_FUNERAL = O_(shirt='#ffffff', jacket='#111111', pants='#111111', shoes='#111', tie='#111', tag='EMINEM', tex={'jacket': 'wool'})
O_EM_2010 = O_(shirt='#111111', jacket='#2b2d42', pants='#1d1d1d', shoes='#ffffff', sole='#c1121f', tag='EMINEM', sleeves='long',
               hat=('cap', '#111'), tex={'shirt': 'hoodie'}, hood=True, fit='slim')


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


def panel(ctx, lines, cx, cy, t, appear=0.2, w=900):
    p = ease_out_back(clamp((t - appear) / 0.5))
    if p <= 0:
        return
    h = 70 + 64 * len(lines)
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(p, p)
    fill_rrect(ctx, -w / 2, -h / 2, w, h, 30, THEME['black'], 0.9)
    rrect(ctx, -w / 2, -h / 2, w, h, 30)
    ctx.set_line_width(5)
    col(ctx, THEME['gold'])
    ctx.stroke()
    for i, (s, c, sz) in enumerate(lines):
        text(ctx, s, 0, -h / 2 + 66 + i * 64, sz, c, outline='#000', ow=4)
    ctx.restore()


def snow(ctx, t, x0, y0, w, h, n=60, seed=3):
    rng = random.Random(seed)
    for i in range(n):
        x = x0 + (rng.uniform(0, w) + math.sin(t + i) * 12) % w
        y = y0 + (rng.uniform(0, h) + t * rng.uniform(40, 90)) % h
        fill_ellipse(ctx, x, y, 3.5, 3.5, '#ffffff', 0.85)


# ================================================================ S1 lunchroom battle (hook)
def scene1(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1150, [(0, '#c9c2a6'), (1, '#a8a089')])
    # cinder-block wall
    for row in range(16):
        y = 230 + row * 56
        off = 60 if row % 2 else 0
        for k in range(-1, 10):
            rrect(ctx, k * 120 + off, y, 116, 52, 4)
            col(ctx, '#d8d1b6')
            ctx.fill()
    # wall clock + banner
    fill_ellipse(ctx, 900, 640, 56, 56, '#ffffff')
    ctx.arc(900, 640, 56, 0, 2 * PI)
    ctx.set_line_width(8)
    col(ctx, '#222')
    ctx.stroke()
    line(ctx, 900, 640, 900 + math.sin(t * 0.5) * 36, 640 - math.cos(t * 0.5) * 36, 5, '#222')
    line(ctx, 900, 640, 920, 620, 7, '#222')
    fill_rrect(ctx, 80, 590, 560, 90, 10, '#1d3557')
    text(ctx, 'DETROIT • LUNCHROOM', 360, 635, 40, '#ffffff')
    # floor
    vgrad(ctx, 0, 1050, W, H - 1050, [(0, '#8c8c80'), (1, '#5b5b52')])
    for i in range(12):
        line(ctx, 0, 1080 + i * 70, W, 1080 + i * 70, 2, '#4a4a42', 0.5)
    # crowd of students behind, banging the beat on the table
    rng = random.Random(12)
    beat = abs(math.sin(t * PI * 2.2))
    for i in range(7):
        P, O = crowd_person(rng)
        O['fit'] = 'baggy'
        P.build = rng.uniform(0.9, 1.05)
        x = 95 + i * 148
        draw_person(ctx, P, O, x, 1240, 470, 'front', t, 'clap' if i % 2 else 'cheer_one', 'cheer' if i % 3 == 0 else 'happy',
                    phase=i * 0.4, upper_only=True)
    # long table with trays
    fill_rrect(ctx, 30, 1030, 1020, 50, 10, '#b5651d')
    rect(ctx, 60, 1080, 960, 30, '#7a4412')
    for k in range(5):
        tx = 110 + k * 200
        fill_rrect(ctx, tx, 1010 - 6 * beat * (k % 2), 120, 26, 6, '#e8e8e8')
        fill_ellipse(ctx, tx + 35, 1020 - 6 * beat * (k % 2), 18, 8, '#f4a261')
        fill_ellipse(ctx, tx + 85, 1020 - 6 * beat * (k % 2), 14, 8, '#2a9d8f')
    # battle: Eminem (teen) vs opponent, Proof hyping beside Eminem
    opp = Person('#8d5524', 'fade', '#120c08', build=1.05)
    draw_person(ctx, opp, O_(shirt='#c1121f', pants='#1d1d1d', shoes='#fff', hat=('cap_tilt', '#111'), tex={}), 830, 1420, 560,
                'l', t, 'idle_talk', 'serious', phase=0.7)
    draw_person(ctx, EMINEM_TEEN, O_EM_TEEN, 560, 1420, 550, 'r', t, 'idle_talk', 'talk', talk=True, phase=0.2)
    draw_person(ctx, PROOF_TEEN, O_PROOF_TEEN, 250, 1420, 590, 'r', t, 'cheer_one', 'cheer', phase=0.5)
    # sound bubbles from Eminem's bars
    for k in range(3):
        tt = (t * 0.6 + k / 3) % 1.0
        fill_ellipse(ctx, 640 + tt * 120, 860 - tt * 140, 14 + tt * 20, 10 + tt * 14, THEME['gold'], 0.6 * (1 - tt))
    panel(ctx, [('PROOF SNUCK EMINEM INTO', '#ffffff', 46), ('HIS HIGH SCHOOL LUNCHROOM', THEME['gold'], 48),
                ('JUST TO BATTLE RAP', '#ffffff', 46)], 540, 400, t)


# ================================================================ S2 Hip-Hop Shop open mic
def scene2(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1150, [(0, '#2b1d14'), (1, '#4a3222')])
    # shop sign
    fill_rrect(ctx, 150, 240, 780, 110, 14, '#111')
    on = 0.75 + 0.25 * (int(t * 6) % 7 != 0)
    radial_glow(ctx, 540, 295, 380, '#e0b93f', 0.18 * on)
    text(ctx, 'THE HIP-HOP SHOP', 540, 280, 54, THEME['gold'], a=on)
    text(ctx, 'WEST 7 MILE • DETROIT', 540, 326, 24, '#ffffff', a=on)
    # clothing racks with jerseys & tees + sneaker wall
    for k in range(9):
        x = 70 + k * 108
        line(ctx, x - 40, 420, x + 40, 420, 4, '#999')
        c = ['#c1121f', '#1d3557', '#e0b93f', '#2a9d8f', '#ffffff', '#6b7f3a', '#8338ec', '#111111', '#fb5607'][k]
        sway = math.sin(t * 1.5 + k) * 3
        poly(ctx, [(x - 34 + sway, 430), (x + 34 + sway, 430), (x + 30 + sway, 540), (x - 30 + sway, 540)], c)
        text(ctx, str(10 + k * 7), x + sway, 480, 24, '#ffffff' if c != '#ffffff' else '#111')
    for r in range(3):
        rect(ctx, 60, 580 + r * 70, 960, 8, '#6b4a2b')
        for k in range(10):
            fill_rrect(ctx, 80 + k * 94, 548 + r * 70, 70, 30, 10, ['#ffffff', '#c1121f', '#111', '#e0b93f'][(k + r) % 4])
    # floor
    vgrad(ctx, 0, 1000, W, H - 1000, [(0, '#3a2c22'), (1, '#1d1612')])
    # small stage
    poly(ctx, [(200, 1010), (880, 1010), (940, 1060), (140, 1060)], '#2b2b2b')
    rect(ctx, 140, 1060, 800, 30, '#1a1a1a')
    # turntables
    fill_rrect(ctx, 760, 900, 180, 110, 8, '#111')
    for k in range(2):
        ctx.save()
        ctx.translate(800 + k * 100, 930)
        ctx.scale(1, 0.4)
        ctx.rotate(t * 3)
        fill_ellipse(ctx, 0, 0, 36, 36, '#222')
        line(ctx, 0, 0, 30, 0, 3, '#e0b93f')
        ctx.restore()
    # Proof hosting with mic, Eminem rapping (face audience)
    draw_person(ctx, PROOF, O_PROOF_SHOP, 330, 1040, 470, 'r', t, 'mic', 'cheer', phase=0.2)
    draw_person(ctx, EMINEM, O_EM_SHOP, 620, 1040, 450, 'front', t, 'mic', 'talk', talk=True, phase=0.8)
    # crowd facing the stage (backs)
    rng = random.Random(22)
    for row in range(2):
        for i in range(7):
            P, O = crowd_person(rng)
            O['fit'] = 'baggy'
            x = 70 + i * 160 + row * 80
            draw_person(ctx, P, O, x, 1600 + row * 250, 560, 'back', t, 'cheer' if (i + row) % 3 == 0 else 'clap', 'happy',
                        phase=i + row)
    chip(ctx, 'OPEN MIC • HOSTED BY PROOF', 540, 1120, t, 0.4, size=28)


# ================================================================ S3 D12 on a Detroit rooftop
def scene3(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1200, [(0, '#2b2d42'), (0.6, '#8d5a97'), (1, '#f4a261')])
    # distant towers (generic downtown skyline)
    for k, (x, w_, h_) in enumerate(((120, 120, 380), (260, 90, 300), (420, 140, 520), (590, 110, 440), (720, 160, 600), (900, 120, 360))):
        rect(ctx, x, 1100 - h_, w_, h_, '#1f2235')
        for wy in range(int(1100 - h_ + 20), 1090, 26):
            for wx in range(int(x + 12), int(x + w_ - 12), 22):
                rect(ctx, wx, wy, 10, 12, '#ffd56b', 0.35 + 0.3 * math.sin(t + wx + wy))
    # rooftop & water tower
    rect(ctx, 0, 1100, W, H - 1100, '#3a3a3a')
    rect(ctx, 0, 1100, W, 16, '#5a5a5a')
    fill_rrect(ctx, 820, 760, 180, 220, 20, '#6b4a2b')
    for k in range(4):
        line(ctx, 840 + k * 45, 980, 830 + k * 50, 1100, 6, '#4a3222')
    # big graffiti D12
    p = ease_out_back(clamp((t - 0.2) / 0.5))
    ctx.save()
    ctx.translate(540, 520)
    ctx.scale(p, p)
    ctx.rotate(-0.05)
    text(ctx, 'D12', 0, 0, 220, THEME['gold'], outline='#111', ow=16, shadow=True)
    ctx.restore()
    # birds over the skyline
    for k in range(5):
        bx = (t * 90 + k * 230) % (W + 100) - 50
        by = 300 + math.sin(t * 2 + k) * 20 + k * 25
        fl = math.sin(t * 12 + k) * 8
        line(ctx, bx - 16, by - fl, bx, by, 3, '#1b1b1b')
        line(ctx, bx, by, bx + 16, by - fl, 3, '#1b1b1b')
    # the group at its 1996 formation: every member identified (approximate looks, no likeness)
    BIZARRE = Person('#4f2c1d', 'buzz', '#0d0907', facial='goatee', build=1.65)
    KUNIVA = Person('#5a3424', 'cornrows', '#0d0907', facial='goatee', build=1.05)
    KONARTIS = Person('#6b3e26', 'fade', '#0d0907', facial='stubble', build=1.0)
    BUGZ = Person('#4a2a1c', 'fade', '#0d0907', facial='mustache', build=1.05)
    members = [
        (165, BIZARRE, O_(shirt='#e9e9e9', pants='#2f4a72', shoes='#fff', chain='gold', pendant='BIZARRE', hat=('cap_back', '#c1121f'), tex={'pants': 'denim'}), 'stand', 560),
        (315, KUNIVA, O_(shirt='#6b7f3a', pants='#1d1d1d', shoes='#e0b93f', chain='gold', pendant='KUNIVA', tex={}), 'power', 550),
        (460, PROOF, O_PROOF_D12, 'power', 560),
        (620, EMINEM, O_EM_D12, 'stand', 540),
        (775, KONARTIS, O_(shirt='#1d3557', pants='#2f4a72', shoes='#fff', tag='KON ARTIS', hat=('beanie', '#111'), tex={'pants': 'denim'}), 'stand', 550),
        (925, BUGZ, O_(shirt='#111111', jacket='#3a3a3a', pants='#1d1d1d', shoes='#fff', chain='gold', pendant='BUGZ', tex={'jacket': 'leather'}), 'power', 545),
    ]
    for k, (x, P, O, act, hh) in enumerate(members):
        draw_person(ctx, P, O, x, 1380 + (k % 2) * 10, hh, 'front', t, act, 'happy' if P is PROOF else 'serious', phase=k)
    chip(ctx, 'DETROIT • 1996', 540, 300, t, 0.3, size=30)


# ================================================================ S4 winter wedding, best man toast
def scene4(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1150, [(0, '#3a2f3f'), (1, '#5a4656')])
    # big window with snow
    fill_rrect(ctx, 100, 250, 880, 420, 12, '#1b2a44')
    snow(ctx, t, 100, 250, 880, 420)
    for k in range(1, 4):
        line(ctx, 100 + k * 220, 250, 100 + k * 220, 670, 8, '#e9e2d0')
    rrect(ctx, 100, 250, 880, 420, 12)
    ctx.set_line_width(12)
    col(ctx, '#e9e2d0')
    ctx.stroke()
    # string lights
    for k in range(22):
        x = 60 + k * 46
        y = 230 + math.sin(k * 0.6) * 16
        on = (int(t * 4) + k) % 3 != 0
        fill_ellipse(ctx, x, y, 8, 8, '#ffe8a3' if on else '#8a7a4a')
        if on:
            radial_glow(ctx, x, y, 26, '#ffe8a3', 0.35)
    # floor
    vgrad(ctx, 0, 1000, W, H - 1000, [(0, '#6b5a48'), (1, '#3a2f26')])
    # wedding cake
    fill_rrect(ctx, 820, 900, 140, 70, 8, '#ffffff')
    fill_rrect(ctx, 840, 850, 100, 52, 8, '#ffffff')
    fill_rrect(ctx, 860, 815, 60, 38, 8, '#ffffff')
    rect(ctx, 790, 970, 200, 30, '#e9e2d0')
    # Proof toasting (best man) and Eminem
    draw_person(ctx, PROOF, O_PROOF_TUX, 360, 1250, 600, 'r', t, 'cheer_one', 'happy', phase=0.2)
    gx, gy = 420, 1250 - 600 * 0.98
    draw_person(ctx, EMINEM, O_EM_TUX, 640, 1250, 580, 'l', t, 'stand', 'happy', phase=0.6)
    # champagne glass in Proof's raised hand area
    line(ctx, gx, gy + 20, gx, gy + 50, 4, '#e9e9e9')
    poly(ctx, [(gx - 16, gy - 20), (gx + 16, gy - 20), (gx + 6, gy + 20), (gx - 6, gy + 20)], '#fff3b0', 0.8)
    # guests seated at round tables (upper bodies), facing the toast
    rng = random.Random(44)
    for i in range(6):
        P, O = crowd_person(rng)
        O['hat'] = None
        O['jacket'] = rng.choice(['#111111', '#2b2d42', '#5a1a2a'])
        x = 100 + i * 175
        draw_person(ctx, P, O, x, 1720, 520, 'back', t, 'clap' if i % 2 else 'stand', 'happy', phase=i, upper_only=True)
    fill_rrect(ctx, 30, 1560, 1020, 40, 14, '#f5f1e6')
    chip(ctx, 'JANUARY 2006 • BEST MAN', 540, 310, t, 0.3, size=30)


# ================================================================ S5 2004 video set
def scene5(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#121212'), (1, '#1f1f1f')])
    # soundstage lights
    for k, x in enumerate((140, 940)):
        line(ctx, x, 1150, x, 520, 8, '#555')
        fill_rrect(ctx, x - 60, 440, 120, 90, 12, '#2b2b2b')
        fill_ellipse(ctx, x + (40 if k == 0 else -40), 485, 36, 36, '#fff5d6')
        g = cairo.LinearGradient(x, 485, 540, 1100)
        g.add_color_stop_rgba(0, 1, 0.97, 0.85, 0.35)
        g.add_color_stop_rgba(1, 1, 0.97, 0.85, 0.0)
        poly(ctx, [(x, 470), (x, 500), (680 if k == 0 else 400, 1150), (400 if k == 0 else 680, 1150)])
        ctx.set_source(g)
        ctx.fill()
    # backdrop
    fill_rrect(ctx, 260, 300, 560, 380, 10, '#3d405b')
    text(ctx, 'ON SET', 540, 360, 46, '#ffffff', a=0.7)
    # camera on dolly track
    rect(ctx, 40, 1280, 1000, 14, '#777')
    dx = 600 + math.sin(t * 0.6) * 80
    fill_rrect(ctx, dx - 60, 1180, 160, 70, 10, '#1d1d1d')
    fill_rrect(ctx, dx + 90, 1195, 70, 40, 8, '#333')
    fill_ellipse(ctx, dx - 20, 1265, 22, 22, '#444')
    fill_ellipse(ctx, dx + 60, 1265, 22, 22, '#444')
    fill_ellipse(ctx, dx + 165, 1215, 14, 14, '#5aa0ff' if int(t * 2) % 2 else '#1d3557')
    # Proof and Eminem on set
    draw_person(ctx, PROOF, O_PROOF_SET, 400, 1150, 560, 'r', t, 'idle_talk', 'talk', talk=True, phase=0.3)
    draw_person(ctx, EMINEM, O_EM_SET, 680, 1150, 540, 'l', t, 'stand', 'serious', phase=0.7)
    # crew: boom operator
    crew = Person('#e0ac8a', 'ponytail', '#6b4a2b', female=True)
    draw_person(ctx, crew, O_(shirt='#111', pants='#2b2d42', shoes='#fff', hat=('cap_back', '#111')), 950, 1150, 480, 'l', t,
                'cheer_one', 'neutral', phase=0.2)
    line(ctx, 990, 700, 640, 560, 6, '#999')
    fill_rrect(ctx, 600, 535, 70, 36, 14, '#555')
    # clapperboard snapping
    snap = abs(math.sin(t * 1.5))
    ctx.save()
    ctx.translate(200, 1240)
    fill_rrect(ctx, -110, -60, 220, 150, 8, '#111')
    text(ctx, 'LIKE TOY SOLDIERS', 0, -20, 22, '#ffffff')
    text(ctx, '2004 • TAKE 1', 0, 30, 22, THEME['gold'])
    ctx.rotate(-0.4 * snap)
    for k in range(6):
        rect(ctx, -110 + k * 37, -92, 37, 28, '#ffffff' if k % 2 else '#111')
    ctx.restore()
    # director's chair
    fill_rrect(ctx, 820, 1200, 200, 64, 8, '#6b2f1a')
    text(ctx, 'DIRECTOR', 920, 1232, 24, '#ffffff')
    line(ctx, 840, 1264, 1000, 1330, 8, '#3a2414')
    line(ctx, 1000, 1264, 840, 1330, 8, '#3a2414')
    chip(ctx, 'MUSIC VIDEO • 2004', 540, 1000, t, 0.3, size=30)


# ================================================================ S6 8 Mile Road, April 11, 2006 (non-graphic)
def scene6(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1150, [(0, '#05060f'), (1, '#1b1d33')])
    for i in range(40):
        rr = random.Random(i)
        fill_ellipse(ctx, rr.uniform(40, 1040), rr.uniform(220, 600), 2, 2, '#ffffff', 0.4 + 0.4 * math.sin(t * 2 + i))
    # club exterior (generic)
    rect(ctx, 120, 560, 840, 520, '#24222c')
    fill_rrect(ctx, 300, 600, 480, 100, 10, '#111')
    neon = 0.5 + 0.5 * (int(t * 5) % 6 != 0)
    text(ctx, 'CLUB', 540, 650, 64, '#ff3d6e', a=neon)
    rect(ctx, 470, 840, 140, 240, '#0d0d10')
    for k in range(3):
        rect(ctx, 170 + k * 260, 760, 120, 60, '#3a3a50')
    # street sign
    line(ctx, 960, 1180, 960, 760, 10, '#5a5f6b')
    fill_rrect(ctx, 850, 720, 210, 56, 8, '#0f6b3a')
    text(ctx, '8 MILE RD', 955, 748, 32, '#ffffff')
    # road
    rect(ctx, 0, 1080, W, 300, '#20222b')
    for i in range(8):
        rect(ctx, i * 150, 1220, 90, 8, '#e9d36b', 0.8)
    rect(ctx, 0, 1380, W, H - 1380, '#3a3542')
    # police cars arrive after "gunfire" (local ~6.5s)
    if t > 6.3:
        px = lerp(-400, 260, ease((t - 6.3) / 1.0))
        draw_car(ctx, px, 1300, 440, '#f5f5f5', facing=1, t=t, kind='police', speed=400)
        on = int(t * 6) % 2
        rect(ctx, 0, 0, W, H, '#ff1f3d' if on else '#1f6dff', 0.1)
    # police tape
    if t > 7.0:
        p = ease((t - 7.0) / 0.6)
        line(ctx, 80, 1130, 80 + 920 * p, 1110, 18, '#ffd60a')
        for k in range(int(9 * p)):
            text(ctx, 'POLICE LINE', 150 + k * 110, 1120, 14, '#111')
    # onlookers: shocked, comforting each other (faces), no violence shown
    rng = random.Random(66)
    for k, (x, fc, act, ex) in enumerate(((140, 'r', 'hands_up', 'shock'), (300, 'l', 'comfort', 'worried'),
                                          (760, 'r', 'phone', 'shock'), (900, 'l', 'stand', 'sad'))):
        P, O = crowd_person(rng)
        O['fit'] = 'baggy'
        act_ = act if t > 5.5 else 'stand'
        ex_ = ex if t > 5.5 else 'neutral'
        draw_person(ctx, P, O, x, 1560, 560, fc, t, act_, ex_, phase=k)
    chip(ctx, 'APRIL 11, 2006', 540, 470, t, 0.3, size=36)
    # respectful dim at "Proof was killed"
    if t > 7.6:
        rect(ctx, 0, 0, W, H, '#000000', 0.45 * ease((t - 7.6) / 0.8))


# ================================================================ S7 street memorial
def scene7(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1250, [(0, '#1a1622'), (1, '#2c2433')])
    # brick wall with a painted tribute mural (no likeness, just name + mic)
    for row in range(26):
        y = 230 + row * 40
        off = 45 if row % 2 else 0
        for k in range(-1, 12):
            rect(ctx, k * 96 + off, y, 92, 36, '#4a2c2a' if (k + row) % 3 else '#55322f')
    fill_rrect(ctx, 150, 330, 780, 460, 30, '#6b7f3a')
    text(ctx, 'R.I.P.', 540, 420, 70, THEME['gold'], outline='#111', ow=8)
    text(ctx, 'PROOF', 540, 540, 150, '#ffffff', outline='#111', ow=12)
    text(ctx, '1973 – 2006', 540, 670, 54, THEME['gold'], outline='#111', ow=6)
    line(ctx, 840, 380, 840, 520, 8, '#c9ccd1')
    fill_ellipse(ctx, 840, 370, 26, 34, '#9aa0a6')
    # ground
    vgrad(ctx, 0, 1150, W, H - 1150, [(0, '#3a3542'), (1, '#1d1a22')])
    # candles & flowers
    rng = random.Random(7)
    for i in range(18):
        x = 120 + i * 50 + rng.uniform(-10, 10)
        y = 1170 + (i % 3) * 18
        rect(ctx, x - 9, y - 40, 18, 40, '#fff4d6')
        fl = 1 + 0.15 * math.sin(t * 20 + i)
        radial_glow(ctx, x, y - 48, 34, '#ffcc66', 0.45)
        fill_ellipse(ctx, x, y - 48, 5, 11 * fl, '#ffb703')
    for i in range(10):
        x = 160 + i * 85
        fill_ellipse(ctx, x, 1230, 16, 12, ['#ff4d6d', '#ffd60a', '#ffffff', '#c77dff'][i % 4])
    # balloons
    for k, c in enumerate(('#e0b93f', '#6b7f3a', '#ffffff')):
        bx = 900 + k * 40
        by = 900 + math.sin(t * 1.5 + k) * 12 - k * 30
        line(ctx, bx, by + 40, 880, 1160, 2, '#ddd')
        fill_ellipse(ctx, bx, by, 34, 42, c)
    # mourners: one kneeling (upper body low), one standing with candle
    m1 = Person('#6b3e26', 'locs', '#120c08', female=True)
    m2 = Person('#4f2c1d', 'fade', '#0d0907', facial='goatee', build=1.1)
    draw_person(ctx, m2, O_(shirt='#111', pants='#2f4a72', shoes='#fff', hood_up=True, sleeves='long', tex={'shirt': 'hoodie', 'pants': 'denim'}),
                260, 1560, 600, 'back', t, 'candle', 'sad', phase=0.3)
    draw_person(ctx, m1, O_(shirt='#6b7f3a', pants='#1d1d1d', shoes='#fff', jacket='#2b2b2b'), 560, 1480, 600, 'back', t, 'candle',
                'sad', phase=1.1, upper_only=True)
    chip(ctx, 'GONE AT 32', 540, 900, t, 0.3, size=40)


# ================================================================ S8 funeral chapel
def scene8(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1200, [(0, '#2a2420'), (1, '#4a3c30')])
    # stained glass windows (abstract)
    for k, x in enumerate((110, 430, 750)):
        ctx.save()
        rrect(ctx, x, 260, 220, 460, 110)
        ctx.clip()
        for i in range(10):
            for j in range(5):
                c = ['#e0b93f', '#6b7f3a', '#8a1c2b', '#1d3557', '#c77dff'][(i + j + k) % 5]
                a_ = 0.6 + 0.3 * math.sin(t * 1.5 + i + j)
                rect(ctx, x + j * 44, 260 + i * 46, 44, 46, c, a_)
        ctx.restore()
        rrect(ctx, x, 260, 220, 460, 110)
        ctx.set_line_width(10)
        col(ctx, '#2a1d14')
        ctx.stroke()
    # light rays
    for k in range(3):
        g = cairo.LinearGradient(220 + k * 320, 700, 220 + k * 320, 1300)
        g.add_color_stop_rgba(0, 1, 0.95, 0.8, 0.18)
        g.add_color_stop_rgba(1, 1, 0.95, 0.8, 0.0)
        poly(ctx, [(140 + k * 320, 720), (300 + k * 320, 720), (360 + k * 320, 1300), (80 + k * 320, 1300)])
        ctx.set_source(g)
        ctx.fill()
    # floral wreaths + framed portrait (silhouette only)
    for x in (230, 850):
        for i in range(14):
            a_ = i * 2 * PI / 14
            fill_ellipse(ctx, x + math.cos(a_) * 60, 920 + math.sin(a_) * 60, 18, 18, ['#ffffff', '#e0b93f', '#ff4d6d'][i % 3])
        line(ctx, x, 980, x - 40, 1100, 5, '#6b4a2b')
        line(ctx, x, 980, x + 40, 1100, 5, '#6b4a2b')
    fill_rrect(ctx, 150, 760, 160, 190, 8, '#d4af37')
    rect(ctx, 165, 775, 130, 160, '#1d1d24')
    fill_ellipse(ctx, 230, 830, 30, 36, '#0b0b10')
    fill_rrect(ctx, 190, 860, 80, 75, 20, '#0b0b10')
    text(ctx, 'PROOF', 230, 970, 24, THEME['gold'])
    # Eminem at the podium, speaking
    draw_person(ctx, EMINEM, O_EM_FUNERAL, 560, 1290, 600, 'front', t, 'idle_talk', 'sad', talk=True, phase=0.4)
    fill_rrect(ctx, 440, 1010, 240, 280, 10, '#5a3a22')
    fill_ellipse(ctx, 560, 1080, 40, 40, '#d4af37')
    line(ctx, 560, 1010, 600, 940, 4, '#333')
    fill_ellipse(ctx, 604, 934, 10, 12, '#555')
    # packed pews (backs)
    rng = random.Random(88)
    for row in range(3):
        for i in range(8):
            P, O = crowd_person(rng)
            O['hat'] = None
            O['hood_up'] = False
            O['jacket'] = rng.choice(['#111111', '#2b2d42', '#1d1d1d'])
            x = 50 + i * 140 + (row % 2) * 70
            draw_person(ctx, P, O, x, 1640 + row * 140, 470, 'back', t, 'stand', 'sad', phase=i + row, upper_only=True)
        fill_rrect(ctx, 20, 1500 + row * 140, 1040, 40, 10, '#5a3a22')
    chip(ctx, 'THOUSANDS CAME TO SAY GOODBYE', 540, 1360, t, 0.3, size=28)
    if t > 2.4:
        panel(ctx, [('NO EMINEM', '#ffffff', 48), ('WITHOUT PROOF', THEME['gold'], 52)], 540, 520, t, appear=2.4, w=640)


# ================================================================ S9 2010 tribute, Detroit riverfront at night
def scene9(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1100, [(0, '#060a1c'), (1, '#1b2a4a')])
    for i in range(70):
        rr = random.Random(100 + i)
        fill_ellipse(ctx, rr.uniform(40, 1040), rr.uniform(220, 900), rr.uniform(1, 2.6), rr.uniform(1, 2.6), '#ffffff',
                     0.3 + 0.6 * abs(math.sin(t * rr.uniform(1, 3) + i)))
    # a bright star for Proof
    pulse = 1 + 0.25 * math.sin(t * 3)
    radial_glow(ctx, 760, 400, 120 * pulse, '#fff3b0', 0.45)
    star(ctx, 760, 400, 34 * pulse, 12, 5, -PI / 2, '#fff3b0')
    if t > 0.8:
        chip(ctx, 'PROOF', 760, 480, t, 0.8, size=26)
    # skyline across the river + reflections
    for k, (x, w_, h_) in enumerate(((60, 100, 260), (180, 140, 380), (340, 90, 300), (450, 170, 460), (640, 120, 340), (780, 140, 280), (930, 110, 220))):
        rect(ctx, x, 1000 - h_, w_, h_, '#141a30')
        for wy in range(int(1000 - h_ + 16), 990, 24):
            for wx in range(int(x + 10), int(x + w_ - 10), 20):
                if (wx + wy) % 3:
                    rect(ctx, wx, wy, 8, 10, '#ffd56b', 0.6)
    vgrad(ctx, 0, 1000, W, 300, [(0, '#0d1a33'), (1, '#060a1c')])
    for i in range(18):
        y = 1020 + i * 15
        line(ctx, 80 + math.sin(t * 2 + i) * 30, y, 980 + math.sin(t * 2 + i) * 30, y, 2, '#ffd56b', 0.18)
    # railing + walkway
    rect(ctx, 0, 1300, W, H - 1300, '#2b2b33')
    for k in range(12):
        line(ctx, k * 96, 1180, k * 96, 1300, 6, '#8a8f99')
    line(ctx, 0, 1180, W, 1180, 10, '#a9aeb8')
    # Eminem alone at the railing, looking up at the star, notebook in hand
    draw_person(ctx, EMINEM, O_EM_2010, 420, 1560, 640, 'r', t, 'cheer_one' if t > 3.6 else 'stand', 'sad' if t < 3.6 else 'happy',
                phase=0.3, gaze=(0.6, -1))
    fill_rrect(ctx, 300, 1170, 70, 90, 6, '#f5f1e6')
    for k in range(5):
        line(ctx, 310, 1190 + k * 14, 360, 1190 + k * 14, 2, '#1d3557', 0.7)
    chip(ctx, '2010', 540, 1120, t, 0.2, size=32)
    if t > 3.9:
        panel(ctx, [('"YOU\'RE NEVER OVER"', THEME['gold'], 56)], 540, 620, t, appear=3.9, w=760)


# ================================================================ S10 outro: empty stage, single mic, roses (no humans)
def scene10(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#07080a'), (1, '#14170f')])
    # spotlight cone
    g = cairo.LinearGradient(540, 200, 540, 1500)
    g.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.35)
    g.add_color_stop_rgba(1, 1, 0.95, 0.75, 0.05)
    poly(ctx, [(500, 200), (580, 200), (820, 1500), (260, 1500)])
    ctx.set_source(g)
    ctx.fill()
    # dust motes in the light
    for i in range(30):
        rr = random.Random(i)
        x = 540 + rr.uniform(-200, 200)
        y = (rr.uniform(300, 1450) - t * 30 * rr.uniform(0.5, 1.5)) % 1200 + 300
        fill_ellipse(ctx, x, y, 2.5, 2.5, '#fff3b0', 0.5)
    # stage
    fill_ellipse(ctx, 540, 1500, 420, 60, '#2b2b2b')
    rect(ctx, 0, 1500, W, H - 1500, '#111')
    # mic on stand
    line(ctx, 540, 1500, 540, 1080, 10, '#9aa0a6')
    line(ctx, 470, 1500, 610, 1500, 12, '#9aa0a6')
    fill_ellipse(ctx, 540, 1040, 34, 46, '#c9ccd1')
    for k in range(5):
        line(ctx, 510, 1010 + k * 15, 570, 1010 + k * 15, 2, '#777')
    # roses at the base
    for k in range(5):
        x = 440 + k * 50
        line(ctx, x, 1500, x + 10, 1440, 4, '#2d6a4f')
        fill_ellipse(ctx, x + 10, 1436, 16, 14, '#b5172e')
        fill_ellipse(ctx, x + 10, 1432, 8, 7, '#e5383b')
    # dog tags (soldier tribute) hanging from the mic
    sw = math.sin(t * 1.6) * 0.15
    ctx.save()
    ctx.translate(540, 1090)
    ctx.rotate(sw)
    line(ctx, 0, 0, -20, 90, 2, '#c9ccd1')
    line(ctx, 0, 0, 20, 90, 2, '#c9ccd1')
    fill_rrect(ctx, -34, 88, 68, 40, 10, '#c9ccd1')
    text(ctx, 'PROOF', 0, 108, 16, '#111')
    ctx.restore()
    # falling star
    ft = (t * 0.5) % 1.0
    sx, sy = 150 + ft * 700, 260 + ft * 200
    line(ctx, sx - 80, sy - 25, sx, sy, 4, '#fff3b0', 0.6 * (1 - ft))
    sparkle(ctx, sx, sy, 12, '#ffffff', 1 - ft)
    lines = [('Stay tuned to', '#ffffff', 60), ('gangstashorts', THEME['gold'], 96),
             ('for more Hip Hop', '#ffffff', 60), ("legends' stories!", '#b5d36b', 66)]
    for k, (s, c, sz) in enumerate(lines):
        p = ease_out_back(clamp((t - 0.1 - k * 0.15) / 0.45))
        ctx.save()
        ctx.translate(540, 360 + k * 105)
        ctx.scale(p, p)
        text(ctx, s, 0, 0, sz, c, outline='#000000', ow=7, shadow=True)
        ctx.restore()


SLIDES = [
    dict(name='01_hook', title='DID YOU KNOW?', start=0.0, end=8.3, fn=scene1, trivia=True),
    dict(name='02_hip_hop_shop', title='THE HIP-HOP SHOP', start=8.3, end=16.5, fn=scene2),
    dict(name='03_d12', title='D12', start=16.5, end=18.85, fn=scene3),
    dict(name='04_best_man', title='THE BEST MAN', start=18.85, end=24.1, fn=scene4),
    dict(name='05_like_toy_soldiers', title='LIKE TOY SOLDIERS', start=24.1, end=31.15, fn=scene5),
    dict(name='06_8_mile_road', title='8 MILE ROAD', start=31.15, end=38.7, fn=scene6),
    dict(name='07_memorial', title='GONE AT 32', start=38.7, end=41.9, fn=scene7),
    dict(name='08_the_funeral', title='THE FUNERAL', start=41.9, end=48.05, fn=scene8),
    dict(name='09_youre_never_over', title="YOU'RE NEVER OVER", start=48.05, end=53.75, fn=scene9),
    dict(name='10_stay_tuned', title='STAY TUNED', start=53.75, end=58.8, fn=scene10),
]

# flush border: the picture is shrunk to sit inside a border that runs from the frame edge
LOOP_BORDER = 'flush'
FIT_SCALE = 0.76
TITLE_Y = 300
BADGE_POS = (858, 300)
