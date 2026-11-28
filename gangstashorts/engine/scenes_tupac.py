"""Scenes for: content Tupac death."""
import random
from engine import *

# ------------------------------------------------------------------ cast
TUPAC = Person('#8a5a3b', 'bald', facial='goatee', lashes=True, earrings='hoop_gold', brow=1.25,
               eye='#2e1a0f')
SUGE = Person('#4a2a1c', 'bald', facial='goatee', build=1.55)
ANDERSON = Person('#5a3424', 'fade', '#120c08', facial='mustache', build=1.0)
CREW1 = Person('#6b3e26', 'cornrows', '#120c08', facial='goatee', build=1.1)
CREW2 = Person('#3b2219', 'short', '#0d0907', facial='beard', build=1.2)
TYSON = Person('#4f2c1d', 'fade', '#0d0907', build=1.35)
SELDON = Person('#6b3e26', 'bald', facial='mustache', build=1.3)
REF = Person('#e0ac8a', 'short', '#6b4a2b', build=1.0)
KEFFE = Person('#4f2c1d', 'gray_short', '#cfcfcf', facial='gray_beard', beard_color='#dcdcdc', age=60,
               glasses=True)
DETECTIVE = Person('#c68a62', 'short', '#2b1d14', facial='stubble', build=1.1)
JUDGE = Person('#f1c9a5', 'bun', '#5a3b22', female=True)
LAWYER = Person('#e0ac8a', 'short', '#4a2f1c', build=1.0, glasses=False)

O_TUPAC_STRIP = outfit(shirt='#f5f5f5', jacket='#151515', pants='#2f4a72', shoes='#c1121f', sole='#ffffff',
                       chain='gold', pendant='TUPAC', watch=True)
O_TUPAC_STRIP['tex'] = {'jacket': 'leather', 'pants': 'denim'}
O_TUPAC_NIGHT = outfit(shirt='#fbfbf7', pants='#2a3550', shoes='#ffffff', sole='#c1121f', chain='gold',
                       pendant='TUPAC', watch=True, collar=True, sleeves='short')
O_TUPAC_NIGHT['tex'] = {'pants': 'denim'}
O_SUGE = outfit(shirt='#c1121f', pants='#c1121f', shoes='#111111', tag='SUGE', sleeves='long', chain='gold')
O_SUGE['tex'] = {'pants': 'track', 'shirt': 'track'}
O_ANDERSON = outfit(shirt='#e9eef5', pants='#2c4a7a', shoes='#f5f5f5', tag='ORLANDO ANDERSON',
                    hat=None)
O_ANDERSON['tex'] = {'pants': 'denim'}
O_CREW1 = outfit(shirt='#111111', pants='#2a3a5a', shoes='#c1121f', chain='gold', hat=('cap_back', '#111'))
O_CREW1['tex'] = {'pants': 'denim'}
O_CREW2 = outfit(shirt='#2b2d42', pants='#111111', shoes='#ffb703', jacket='#111111')
O_TYSON = outfit(shirtless=True, trunks='#111111', shoes='#111111', sole='#111111', gloves='#b3001b',
                 tag='TYSON', pants='#111111')
O_SELDON = outfit(shirtless=True, trunks='#1d4ed8', shoes='#f5f5f5', sole='#1d4ed8', gloves='#b3001b',
                  tag='SELDON', pants='#1d4ed8', sock='#ffffff')
O_REF = outfit(shirt='#cfe3f7', pants='#111111', shoes='#111111', sleeves='short', collar=True, tie='#111111')
O_KEFFE_TV = outfit(shirt='#2f3a4a', jacket='#11161e', pants='#222', shoes='#222', tag='KEFFE D',
                    chain=None)
O_KEFFE_COURT = outfit(shirt='#e9e9e9', jacket='#3a3f47', pants='#3a3f47', shoes='#222', tag='KEFFE D',
                       tie='#5a1a1a')
O_DET = outfit(shirt='#f1efe6', jacket='#8a6d4b', pants='#3a3a3a', shoes='#3a2a1a', tie='#7a1f1f',
               watch=True)
O_DET['tex'] = {'jacket': 'wool'}
O_JUDGE = outfit(shirt='#111111', jacket='#0d0d0d', pants='#111', shoes='#111', sleeves='long', collar=True)
O_LAWYER = outfit(shirt='#ffffff', jacket='#1f2a44', pants='#1f2a44', shoes='#111', tie='#2a6fdb')
O_LAWYER['tex'] = {'jacket': 'wool'}
O_KEFFE_COURT['tex'] = {'jacket': 'wool'}


def stars_bg(ctx, t, seed, n=70, ymax=900):
    rng = random.Random(seed)
    for i in range(n):
        x = rng.uniform(40, W - 40)
        y = rng.uniform(60, ymax)
        r = rng.uniform(1.2, 3.2)
        tw = 0.5 + 0.5 * math.sin(t * rng.uniform(1.5, 4) + i)
        fill_ellipse(ctx, x, y, r, r, '#ffffff', 0.35 + 0.6 * tw)


def palm(ctx, x, y, hgt, t, phase=0.0, c='#0d2b1f'):
    sway = math.sin(t * 1.3 + phase) * 0.04
    tx = x + math.sin(sway) * hgt
    ty = y - hgt
    ctx.move_to(x - 10, y)
    ctx.curve_to(x - 6, y - hgt * 0.5, tx - 8, ty + hgt * 0.3, tx - 5, ty)
    ctx.line_to(tx + 5, ty)
    ctx.curve_to(tx + 8, ty + hgt * 0.3, x + 6, y - hgt * 0.5, x + 10, y)
    ctx.close_path()
    col(ctx, '#3b2a1a')
    ctx.fill()
    for k in range(8):
        a = -PI / 2 + (k - 3.5) * 0.42 + sway * 3 + 0.05 * math.sin(t * 2 + k)
        L = hgt * 0.42
        ex_ = tx + math.cos(a) * L
        ey_ = ty + math.sin(a) * L * 0.6 + L * 0.35
        ctx.move_to(tx, ty)
        ctx.curve_to(tx + math.cos(a) * L * 0.5, ty + math.sin(a) * L * 0.5 - 20, ex_, ey_ - 30, ex_, ey_)
        ctx.curve_to(ex_ - 10, ey_ - 10, tx + math.cos(a) * L * 0.4, ty + math.sin(a) * L * 0.3, tx, ty + 6)
        col(ctx, c)
        ctx.fill()


def skyline(ctx, t, seed, base_y, color='#160f2e', win='#ffd56b', count=9, hmin=180, hmax=520):
    rng = random.Random(seed)
    x = 30
    while x < W:
        bw = rng.uniform(70, 150)
        bh = rng.uniform(hmin, hmax)
        rect(ctx, x, base_y - bh, bw, bh, color)
        for wy in range(int(base_y - bh + 18), int(base_y - 14), 22):
            for wx in range(int(x + 10), int(x + bw - 12), 18):
                if rng.random() < 0.55:
                    on = 0.5 + 0.5 * math.sin(t * rng.uniform(0.3, 1.5) + wx * 0.1 + wy)
                    rect(ctx, wx, wy, 9, 11, win, 0.35 + 0.55 * on)
        x += bw + rng.uniform(4, 20)


def chip(ctx, s, x, y, t, appear=0.0, bg='#c1121f', fg='#ffffff', size=34):
    p = ease_out_back(clamp((t - appear) / 0.4))
    if p <= 0:
        return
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


# ================================================================== S1 hook
def scene1(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1250, [(0, '#090522'), (0.55, '#2c0f4a'), (1, '#9b2d5f')])
    stars_bg(ctx, t, 1, 60, 700)
    # searchlights
    for k, bx in enumerate((260, 820)):
        a = -PI / 2 + 0.35 * math.sin(t * 0.7 + k * 2)
        g = cairo.LinearGradient(bx, 1050, bx + math.cos(a) * 1100, 1050 + math.sin(a) * 1100)
        g.add_color_stop_rgba(0, 1, 1, 0.85, 0.28)
        g.add_color_stop_rgba(1, 1, 1, 0.85, 0)
        ctx.move_to(bx, 1050)
        ctx.line_to(bx + math.cos(a - 0.05) * 1200, 1050 + math.sin(a - 0.05) * 1200)
        ctx.line_to(bx + math.cos(a + 0.05) * 1200, 1050 + math.sin(a + 0.05) * 1200)
        ctx.close_path()
        ctx.set_source(g)
        ctx.fill()
    skyline(ctx, t, 11, 1110, '#1a0f33', '#ffcf6b', hmin=200, hmax=470)
    # casino tower with year billboard
    rect(ctx, 700, 560, 250, 550, '#24124a')
    for yy in range(600, 1090, 30):
        for xx in range(718, 935, 26):
            rect(ctx, xx, yy, 14, 16, '#ffd56b', 0.35 + 0.4 * (0.5 + 0.5 * math.sin(t * 2 + xx + yy)))
    # billboard counting years
    fill_rrect(ctx, 690, 600, 270, 150, 14, '#0b0b0b')
    rrect(ctx, 690, 600, 270, 150, 14)
    ctx.set_line_width(5)
    col(ctx, THEME['gold'])
    ctx.stroke()
    yr = int(lerp(1996, 2026, ease((tg - 1.4) / 1.8)))
    text(ctx, str(yr), 825, 662, 64, '#ff4d6d', outline='#2b0010', ow=4)
    text(ctx, 'YEARS GO BY', 825, 718, 22, '#ffd56b')
    # bulb marquee sign
    fill_rrect(ctx, 120, 820, 380, 150, 18, '#7a0f2b')
    for i in range(24):
        bx = 135 + (i % 12) * 32 if i < 12 else 135 + (i - 12) * 32
        by = 832 if i < 12 else 958
        on = (int(t * 8) + i) % 3 == 0
        fill_ellipse(ctx, bx + 8, by, 7, 7, '#fff3b0' if on else '#8a6a2a')
    text(ctx, 'CASINO', 310, 895, 64, '#ffe066', outline='#5a0018', ow=5)
    # road
    rect(ctx, 0, 1110, W, 200, '#1d1d26')
    for i in range(8):
        xx = (i * 160 - (t * 0) % 160)
        rect(ctx, xx + 20, 1205, 90, 8, '#e9d36b', 0.85)
    # cars across
    for k, (spd, ln, c, fd) in enumerate([(380, 1180, '#e63946', 1), (300, 1300, '#1d3557', -1),
                                           (420, 1180, '#ffb703', 1), (340, 1300, '#e9ecef', -1)]):
        span = W + 900
        off = (t * spd + k * 600) % span - 450
        x = off if fd > 0 else W - off
        draw_car(ctx, x, ln, 360, c, facing=fd, t=t, speed=spd)
    # sidewalk
    vgrad(ctx, 0, 1300, W, H - 1300, [(0, '#3d3346'), (1, '#1d1724')])
    for i in range(10):
        line(ctx, i * 120, 1300, i * 120 - 160, H, 3, '#ffffff', 0.06)
    palm(ctx, 40, 1330, 470, t, 0.3)
    palm(ctx, 1045, 1330, 470, t, 1.4)
    # pedestrians walking behind tupac
    rng = random.Random(5)
    for k in range(5):
        P, O = crowd_person(rng)
        spd = rng.uniform(60, 95)
        fd = 1 if k % 2 == 0 else -1
        span = W + 300
        off = (t * spd + k * 260) % span - 150
        x = off if fd > 0 else W - off
        draw_person(ctx, P, O, x, 1345, 380, 'r' if fd > 0 else 'l', t, 'walk', 'happy', phase=k)
    # Tupac
    gz = (math.sin(t * 0.8) * 0.8, 0)
    draw_person(ctx, TUPAC, O_TUPAC_STRIP, 540, 1390, 680, 'front', t, 'stand', 'serious', gaze=gz)
    # hook text panel
    p = ease_out_back(clamp((t - 0.25) / 0.5))
    ctx.save()
    ctx.translate(W / 2, 430)
    ctx.scale(p, p)
    fill_rrect(ctx, -440, -135, 880, 270, 30, '#0b0b0b', 0.86)
    rrect(ctx, -440, -135, 880, 270, 30)
    ctx.set_line_width(5)
    col(ctx, THEME['gold'])
    ctx.stroke()
    text(ctx, 'IT TOOK NEARLY 30 YEARS', 0, -70, 54, THEME['gold'], outline='#000', ow=4)
    text(ctx, 'TO CONVICT ANYONE OF', 0, 0, 50, '#ffffff', outline='#000', ow=4)
    text(ctx, "KILLING TUPAC SHAKUR", 0, 68, 54, '#ff4d6d', outline='#000', ow=4)
    ctx.restore()
    for i in range(10):
        a = t * 1.5 + i * 0.63
        sparkle(ctx, W / 2 + math.cos(a) * 470, 430 + math.sin(a) * 160, 10 + 5 * math.sin(t * 4 + i), '#fff3b0', 0.9)


# ================================================================== S2 fight night
def scene2(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#05060f'), (0.5, '#0d1430'), (1, '#05060f')])
    # upper tiers crowd dots with flashes
    rng = random.Random(21)
    for row in range(9):
        y = 330 + row * 46
        for i in range(30):
            x = 50 + i * 34 + (row % 2) * 17
            c = rng.choice(['#3a2b4a', '#4a3b5a', '#2d2440', '#5a4630'])
            fill_ellipse(ctx, x, y + 2 * math.sin(t * 5 + i + row), 12, 13, c)
            if rng.random() < 0.06 and int(t * 10 + i * 7 + row) % 13 == 0:
                radial_glow(ctx, x, y - 6, 34, '#ffffff', 0.9)
                sparkle(ctx, x, y - 6, 14, '#ffffff')
    # banner
    fill_rrect(ctx, 150, 250, 780, 64, 10, '#7a0f1b')
    text(ctx, 'MGM GRAND GARDEN ARENA', 540, 282, 36, '#ffd56b')
    # spotlights on ring
    for k, sx in enumerate((200, 540, 880)):
        sw = 0.12 * math.sin(t * 1.3 + k)
        g = cairo.LinearGradient(sx, 330, 540, 980)
        g.add_color_stop_rgba(0, 1, 1, 0.9, 0.32)
        g.add_color_stop_rgba(1, 1, 1, 0.9, 0.04)
        ctx.move_to(sx - 12, 330)
        ctx.line_to(sx + 12, 330)
        ctx.line_to(540 + 300 + sw * 600, 1000)
        ctx.line_to(540 - 300 + sw * 600, 1000)
        ctx.close_path()
        ctx.set_source(g)
        ctx.fill()
    # ring (stage)
    poly(ctx, [(250, 740), (830, 740), (1000, 920), (80, 920)], '#dfe4ea')
    poly(ctx, [(80, 920), (1000, 920), (1000, 990), (80, 990)], '#1d3557')
    text(ctx, 'HEAVYWEIGHT TITLE • SEPT 7, 1996', 540, 955, 30, '#ffffff')
    # back ropes
    for i, ry_ in enumerate((600, 640, 680)):
        line(ctx, 250, ry_, 830, ry_, 7, ['#c1121f', '#f5f5f5', '#1d4ed8'][i])
    for px_ in (250, 830):
        rect(ctx, px_ - 9, 560, 18, 185, '#c9ccd1')
    # boxers
    ko_t = 7.69
    if t < ko_t:
        draw_person(ctx, TYSON, O_TYSON, 430, 870, 360, 'r', t, 'punch', 'angry', phase=0.2)
        draw_person(ctx, SELDON, O_SELDON, 680, 870, 360, 'l', t, 'guard', 'worried', phase=0.6)
        draw_person(ctx, REF, O_REF, 560, 815, 300, 'front', t, 'stand', 'serious')
    else:
        k = t - ko_t
        fall = ease(k / 0.6)
        draw_person(ctx, REF, O_REF, 600 + 20 * fall, 815, 300, 'front', t, 'point' if k > 0.6 else 'stand',
                    'shock')
        # seldon lying down on canvas
        draw_person(ctx, SELDON, O_SELDON, 640, 875, 360, 'l', t, 'stand', 'shock', rot=fall * PI / 2 * 0.98)
        draw_person(ctx, TYSON, O_TYSON, 400, 870, 360, 'r', t, 'victory' if k > 0.4 else 'punch', 'cheer')
    # front ropes
    for i, ry_ in enumerate((905, 950, 995)):
        line(ctx, 80, ry_ - 130, 1000, ry_ - 130, 8, ['#c1121f', '#f5f5f5', '#1d4ed8'][i])
    for px_ in (80, 1000):
        rect(ctx, px_ - 12, 730, 24, 200, '#c9ccd1')
        fill_rrect(ctx, px_ - 20, 720, 40, 40, 8, '#c1121f')
    # ringside: Tupac front-left, facing ring
    rect(ctx, 0, 990, W, H - 990, '#0a0c18')
    act = 'clap' if t < ko_t else 'cheer'
    draw_person(ctx, TUPAC, O_TUPAC_NIGHT, 215, 1360, 560, 'r', t, act, 'happy' if t < ko_t else 'cheer',
                gaze=(1, -0.3))
    # ringside fans
    rng = random.Random(9)
    for k, x in enumerate((430, 640, 870)):
        P, O = crowd_person(rng)
        draw_person(ctx, P, O, x, 1480, 480, 'back', t, 'clap' if t < ko_t else 'cheer', 'happy', phase=k)
    # back rows crowd (backs)
    for row in range(2):
        for i in range(7):
            P, O = crowd_person(rng)
            x = 70 + i * 160 + (row % 2) * 80
            act = 'cheer' if (t > ko_t and (i + row) % 2 == 0) else 'stand'
            draw_person(ctx, P, O, x, 1700 + row * 190, 540, 'back', t, act, 'happy', phase=i + row)
    chip(ctx, 'LAS VEGAS • 1996', 760, 1040, t, 0.6, bg='#0b0b0b', fg=THEME['gold'], size=30)
    if t > ko_t:
        p = ease_out_back(clamp((t - ko_t) / 0.4))
        ctx.save()
        ctx.translate(820, 520)
        ctx.scale(p, p)
        ctx.rotate(-0.15)
        star(ctx, 0, 0, 120, 80, 14, t, '#ffd60a')
        text(ctx, 'KO!', 0, 0, 80, '#c1121f', outline='#000', ow=5)
        text(ctx, 'ROUND 1', 0, 62, 26, '#000000')
        ctx.restore()


# ================================================================== S3 lobby
def scene3(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1050, [(0, '#2a1d12'), (1, '#5a3f22')])
    # wall panels
    for i in range(6):
        rect(ctx, 60 + i * 170, 380, 150, 640, '#6e5030', 0.55)
    # chandelier
    sw = math.sin(t * 1.2) * 6
    line(ctx, 540, 230, 540 + sw, 330, 4, '#d4af37')
    fill_ellipse(ctx, 540 + sw, 345, 120, 30, '#d4af37')
    for i in range(9):
        x = 430 + i * 27 + sw
        line(ctx, x, 355, x, 395 + (i % 3) * 10, 2, '#fff2c4')
        sparkle(ctx, x, 397 + (i % 3) * 10, 7 + 4 * math.sin(t * 6 + i), '#ffffff')
    radial_glow(ctx, 540 + sw, 360, 280, '#ffe8a3', 0.25)
    # elevators
    for i, ex_ in enumerate((180, 450, 720)):
        fill_rrect(ctx, ex_, 560, 190, 440, 6, '#a07a2c')
        rect(ctx, ex_ + 10, 575, 82, 425, '#d9b44a')
        rect(ctx, ex_ + 98, 575, 82, 425, '#d9b44a')
        line(ctx, ex_ + 95, 575, ex_ + 95, 1000, 3, '#7a5a1a')
        fill_rrect(ctx, ex_ + 55, 515, 80, 34, 8, '#111')
        floor = (int(t * 2) + i * 3) % 9 + 1
        text(ctx, f'{floor}', ex_ + 80, 532, 24, '#ff5a5a')
        poly(ctx, [(ex_ + 115, 524), (ex_ + 127, 540), (ex_ + 103, 540)], '#7CFC00' if int(t * 3 + i) % 2 else '#245a1a')
    text(ctx, 'ELEVATORS', 540, 480, 34, '#ffe8a3')
    # marble floor perspective
    vgrad(ctx, 0, 1000, W, H - 1000, [(0, '#e9e2d0'), (1, '#b9ae95')])
    for i in range(-6, 14):
        line(ctx, 540 + (i - 4) * 90, 1000, 540 + (i - 4) * 260, H, 2, '#8a7a5a', 0.35)
    for j in range(8):
        y = 1000 + (j ** 1.6) * 30
        line(ctx, 0, y, W, y, 2, '#8a7a5a', 0.35)
    # slot machines on right edge
    for k, sx in enumerate((930,)):
        fill_rrect(ctx, sx, 700, 110, 320, 12, '#3a0f5a')
        fill_rrect(ctx, sx + 12, 760, 86, 70, 6, '#111')
        for j in range(3):
            fill_ellipse(ctx, sx + 26 + j * 29, 795, 11, 11, ['#ffd60a', '#c1121f', '#06d6a0'][(j + int(t * 6)) % 3])
        for j in range(5):
            fill_ellipse(ctx, sx + 15 + j * 20, 715, 6, 6, '#fff3b0' if (int(t * 8) + j) % 2 else '#7a5a1a')
    # bystander (shocked) in background
    by = Person('#e0ac8a', 'ponytail', '#a87b4f', female=True)
    draw_person(ctx, by, outfit(shirt='#2a9d8f', pants='#264653', shoes='#ffffff', dress='#2a9d8f'), 1000, 1060, 360,
                'l', t, 'hands_up' if t > 2.2 else 'stand', 'shock' if t > 2.2 else 'neutral')
    # scuffle
    adv = ease((t - 1.6) / 2.4) * 70
    draw_person(ctx, CREW1, O_CREW1, 300 + adv, 1250, 560, 'r', t, 'push' if t > 2.2 else 'walk', 'angry', phase=1)
    draw_person(ctx, CREW2, O_CREW2, 600 + adv, 1240, 560, 'r', t, 'push' if t > 2.6 else 'walk', 'angry', phase=2)
    draw_person(ctx, SUGE, O_SUGE, 160 + adv, 1330, 640, 'r', t, 'point' if t > 2.0 else 'walk', 'angry', phase=0.5)
    draw_person(ctx, TUPAC, O_TUPAC_NIGHT, 440 + adv, 1330, 610, 'r', t, 'push' if t > 2.4 else 'walk', 'angry')
    back = ease((t - 2.4) / 2.0) * 40
    draw_person(ctx, ANDERSON, O_ANDERSON, 820 + back, 1330, 600, 'l', t,
                'stumble' if t > 2.4 else 'stand', 'shock' if t > 2.3 else 'neutral')
    # security camera + REC overlay
    cx_, cy_ = 960, 330
    line(ctx, cx_ + 40, cy_ - 60, cx_ + 40, cy_ - 10, 8, '#555')
    ctx.save()
    ctx.translate(cx_, cy_)
    ctx.rotate(0.3 + 0.25 * math.sin(t * 0.9))
    fill_rrect(ctx, -70, -26, 110, 52, 10, '#e0e0e0')
    fill_ellipse(ctx, -72, 0, 18, 22, '#222')
    fill_ellipse(ctx, 20, -12, 6, 6, '#ff2020' if int(t * 2) % 2 else '#550000')
    ctx.restore()
    # CCTV overlay frame
    for (x0, y0, dx, dy) in ((80, 290, 1, 1), (1000, 290, -1, 1), (80, 1290, 1, -1), (1000, 1290, -1, -1)):
        line(ctx, x0, y0, x0 + dx * 60, y0, 5, '#ffffff', 0.8, cairo.LINE_CAP_SQUARE)
        line(ctx, x0, y0, x0, y0 + dy * 60, 5, '#ffffff', 0.8, cairo.LINE_CAP_SQUARE)
    if int(t * 2) % 2 == 0:
        fill_ellipse(ctx, 120, 330, 12, 12, '#ff2020')
    text(ctx, 'REC  CAM 03', 145, 330, 30, '#ffffff', align='left')
    text(ctx, 'SEP 07 1996', 990, 1250, 28, '#ffffff', align='right')
    # scanlines
    for y in range(240, 1330, 8):
        rect(ctx, 50, y, W - 100, 2, '#000000', 0.06)


# ================================================================== S4 red light
def scene4(ctx, t, tg):
    shake = 0
    shots = [7.74, 7.95, 8.17]
    for s_ in shots:
        if 0 <= t - s_ < 0.18:
            shake = 10 * (1 - (t - s_) / 0.18)
    ctx.save()
    ctx.translate(math.sin(t * 90) * shake, math.cos(t * 77) * shake)
    vgrad(ctx, -20, -20, W + 40, 1100, [(0, '#050817'), (0.6, '#141a3d'), (1, '#5a2a5a')])
    stars_bg(ctx, t, 4, 50, 650)
    fill_ellipse(ctx, 860, 380, 46, 46, '#f8f3dc')
    fill_ellipse(ctx, 878, 370, 46, 46, '#141a3d')
    skyline(ctx, t, 41, 1000, '#0f1430', '#ffd56b', hmin=160, hmax=420)
    # glow from strip
    radial_glow(ctx, 900, 980, 420, '#ff4fa0', 0.25)
    # road
    rect(ctx, -20, 1000, W + 40, 420, '#20222b')
    for i in range(9):
        rect(ctx, i * 140 - 20, 1225, 80, 8, '#f1f1f1', 0.7)
    rect(ctx, -20, 1400, W + 40, 600, '#3a3542')
    rect(ctx, -20, 1400, W + 40, 16, '#9a9aa6')
    # street lamps
    for lx in (330, 1000):
        rect(ctx, lx - 6, 620, 12, 390, '#444a58')
        line(ctx, lx, 625, lx - 70, 625, 8, '#444a58')
        fill_ellipse(ctx, lx - 75, 632, 24, 10, '#fff2c0')
        radial_glow(ctx, lx - 75, 640, 160, '#fff2c0', 0.25)
    palm(ctx, 520, 1000, 360, t, 0.7, '#0a1f17')
    palm(ctx, 760, 1000, 300, t, 2.1, '#0a1f17')
    # traffic signal pole (left)
    rect(ctx, 95, 520, 22, 900, '#5a5f6b')
    rect(ctx, 95, 545, 330, 16, '#5a5f6b')
    fill_rrect(ctx, 360, 540, 74, 200, 12, '#1a1a1a')
    red_on = t < 9.6
    for k, c in enumerate(('#ff2a2a', '#ffcc00', '#22dd55')):
        on = (k == 0 and red_on) or (k == 2 and not red_on)
        fill_ellipse(ctx, 397, 578 + k * 62, 24, 24, c if on else shade(c, 0.25))
        if on:
            radial_glow(ctx, 397, 578 + k * 62, 90, c, 0.55)
    # street signs
    fill_rrect(ctx, 130, 590, 230, 50, 6, '#0f6b3a')
    text(ctx, 'E FLAMINGO RD', 245, 615, 28, '#ffffff')
    fill_rrect(ctx, 130, 650, 180, 46, 6, '#0f6b3a')
    text(ctx, 'KOVAL LN', 220, 673, 28, '#ffffff')
    chip(ctx, 'SEPT 7, 1996 • 11:15 PM', 540, 470, t, 0.3, bg='#0b0b0b', fg=THEME['gold'], size=32)
    # Cadillac (far lane), pulls alongside then speeds away
    cad_arrive = ease((t - 5.4) / 1.8)
    cad_x = lerp(1700, 600, cad_arrive)
    if t > 8.35:
        cad_x = 600 - (t - 8.35) ** 2 * 900
    if t > 5.2:
        # shadowy occupants
        wpts = draw_car(ctx, cad_x, 1130, 720, '#f2f2ee', facing=-1, t=t, kind='cadillac', speed=600,
                        window_tint=0.0)
        ctx.save()
        poly(ctx, wpts)
        ctx.clip()
        for dx in (-90, 50):
            fill_ellipse(ctx, cad_x + dx, 915, 30, 36, '#0b0b10')
            fill_rrect(ctx, cad_x + dx - 50, 945, 100, 100, 26, '#0b0b10')
        poly(ctx, wpts, '#9fc3e6', 0.15)
        ctx.restore()
        for s_ in shots:
            if 0 <= t - s_ < 0.12:
                radial_glow(ctx, cad_x - 30, 925, 200, '#fff2a8', 0.95)
                star(ctx, cad_x - 30, 925, 70, 22, 8, t * 20, '#ffffff')
    # BMW near lane
    bmw_x = lerp(1600, 540, ease(t / 4.3))
    occ = [
        (TUPAC, O_TUPAC_NIGHT, -0.06, 'l', 'pain' if t > 7.8 else 'neutral',
         0.05 * ease((t - 7.8) / 0.8), 'clutch' if t > 7.8 else 'stand'),
        (SUGE, O_SUGE, 0.11, 'l', 'shock' if t > 7.74 else 'serious',
         0.06 * (ease((t - 7.75) / 0.25) - ease((t - 8.9) / 0.5)), 'flinch' if 7.75 < t < 8.9 else 'stand'),
    ]
    draw_car(ctx, bmw_x, 1340, 1000, '#0d0f14', facing=-1, t=t, kind='bmw', speed=0 if t > 4.3 else 500,
             occupants=occ, brake=4.0 < t < 9.6, window_tint=0.12)
    # labels pointing at occupants
    if t > 3.6:
        chip(ctx, 'TUPAC', bmw_x + 60, 1205, t, 3.6, bg='#f2c14e', fg='#111', size=26)
        chip(ctx, 'SUGE KNIGHT', bmw_x - 140, 1265, t, 3.8, bg='#c1121f', fg='#fff', size=24)
    ctx.restore()
    for s_ in shots:
        if 0 <= t - s_ < 0.1:
            rect(ctx, 0, 0, W, H, '#ffffff', 0.45 * (1 - (t - s_) / 0.1))
    # respectful dim after the shots
    if t > 8.2:
        rect(ctx, 0, 0, W, H, '#000000', 0.3 * ease((t - 8.2) / 0.6))
    # police lights after "Suge survives"
    if t > 8.9:
        on = int(t * 6) % 2
        rect(ctx, 0, 0, W, H, '#ff1f3d' if on else '#1f6dff', 0.12)
        px = lerp(-500, 180, ease((t - 8.9) / 1.0))
        draw_car(ctx, px, 1400, 520, '#f5f5f5', facing=1, t=t, kind='police', speed=500)


# ================================================================== S5 six days
def scene5(ctx, t, tg):
    # six day/night cycles between 0.4 and 3.4s, then night
    cyc = clamp((t - 0.4) / 3.0) * 6
    phase = cyc % 1.0
    day = math.sin(phase * PI) if cyc < 6 else 0
    if t > 3.4:
        day = 0
    top = mix('#0a0e26', '#4fa3e0', day)
    bot = mix('#3a2350', '#ffd29a', day)
    vgrad(ctx, 0, 0, W, 1050, [(0, top), (1, bot)])
    if day < 0.5:
        stars_bg(ctx, t, 7, 50, 600)
    # sun/moon arc
    ang = PI * phase
    sx = 540 - math.cos(ang) * 420
    sy = 820 - math.sin(ang) * 420
    if cyc < 6 and t < 3.4:
        fill_ellipse(ctx, sx, sy, 40, 40, '#ffd166' if day > 0.2 else '#f8f3dc')
    else:
        fill_ellipse(ctx, 840, 330, 40, 40, '#f8f3dc')
    # hospital
    rect(ctx, 130, 520, 820, 540, '#d8dce3')
    rect(ctx, 130, 520, 820, 70, '#1d4e89')
    text(ctx, 'UNIVERSITY MEDICAL CENTER', 540, 556, 40, '#ffffff')
    for r in range(5):
        for c in range(9):
            lit = (r * 9 + c) % 4 != 0
            rect(ctx, 160 + c * 88, 620 + r * 70, 60, 44, '#ffe9a8' if lit and day < 0.6 else '#8fb4d8',
                 0.9)
    fill_rrect(ctx, 430, 900, 220, 160, 8, '#5a7ea6')
    fill_rrect(ctx, 470, 860, 140, 34, 6, '#c1121f')
    text(ctx, 'EMERGENCY', 540, 877, 22, '#ffffff')
    fill_ellipse(ctx, 870, 470, 44, 44, '#1d4e89')
    text(ctx, 'H', 870, 470, 50, '#ffffff')
    # ground
    vgrad(ctx, 0, 1050, W, H - 1050, [(0, '#4a4a56'), (1, '#24242c')])
    # ambulance
    amb_x = 900
    fill_rrect(ctx, amb_x - 160, 960, 300, 140, 16, '#f4f4f4')
    rect(ctx, amb_x - 160, 1030, 300, 16, '#c1121f')
    fill_rrect(ctx, amb_x + 70, 975, 60, 50, 8, '#26303f')
    for wx in (amb_x - 100, amb_x + 80):
        fill_ellipse(ctx, wx, 1102, 26, 26, '#111')
    on = int(t * 5) % 2
    fill_rrect(ctx, amb_x - 40, 945, 60, 16, 5, '#ff2a2a' if on else '#1f6dff')
    # flowers & candles memorial growing
    n = int(4 + clamp(t / 4) * 16)
    rng = random.Random(3)
    for i in range(n):
        fx = 330 + rng.uniform(0, 420)
        fy = 1095 + rng.uniform(0, 40)
        c = rng.choice(['#ff4d6d', '#ffd60a', '#ffffff', '#c77dff'])
        fill_ellipse(ctx, fx, fy, 12, 10, c)
        fill_ellipse(ctx, fx, fy, 4, 4, '#ffd166')
    # doves fly up when "passes away"
    if t > 2.0:
        for k in range(3):
            dt = t - 2.0 - k * 0.3
            if dt > 0:
                dx = 540 + (k - 1) * 120 + dt * 60
                dy = 820 - dt * 160
                fl = math.sin(t * 14 + k) * 14
                poly(ctx, [(dx, dy), (dx - 26, dy - 8 - fl), (dx - 6, dy + 6)], '#ffffff')
                poly(ctx, [(dx, dy), (dx + 26, dy - 8 - fl), (dx + 6, dy + 6)], '#ffffff')
                fill_ellipse(ctx, dx, dy + 4, 10, 6, '#ffffff')
    # consoling pair (faces)
    w1 = Person('#6b3e26', 'locs', '#1a120c', female=True)
    w2 = Person('#8d5524', 'afro', '#120c08', female=True)
    draw_person(ctx, w1, outfit(shirt='#5e548e', pants='#2b2d42', shoes='#ffffff', dress='#5e548e'), 150, 1290, 470,
                'r', t, 'comfort', 'sad', phase=0.3)
    draw_person(ctx, w2, outfit(shirt='#111111', pants='#2b2d42', shoes='#c1121f', jacket='#3a5a40'), 300, 1290, 470,
                'l', t, 'stand', 'sad', phase=1.1)
    # vigil crowd (backs facing hospital) holding candles / signs
    rng = random.Random(17)
    signs = ['PRAY FOR PAC', 'WE LOVE YOU PAC', 'PRAY FOR PAC']
    k = 0
    for row in range(2):
        for i in range(5 if row == 0 else 6):
            P, O = crowd_person(rng)
            x = 470 + i * 140 if row == 0 else 80 + i * 180
            y = 1330 if row == 0 else 1600
            hh = 470 if row == 0 else 540
            if row == 1 and i in (1, 4):
                draw_person(ctx, P, O, x, y, hh, 'front', t, 'sign', 'sad', phase=i, sign_text=signs[k % 3])
                k += 1
            else:
                draw_person(ctx, P, O, x, y, hh, 'back', t, 'candle', 'sad', phase=i + row)
    # day counter
    d = min(6, int(cyc) + 1) if t > 0.4 else 1
    chip(ctx, f'DAY {d} OF 6', 540, 290, t, 0.2, bg='#0b0b0b', fg=THEME['gold'], size=36)
    if t > 2.1:
        chip(ctx, 'SEPTEMBER 13, 1996', 540, 380, t, 2.1, bg='#c1121f', fg='#ffffff', size=32)
    if t > 4.4:
        p = ease_out_back(clamp((t - 4.4) / 0.5))
        ctx.save()
        ctx.translate(540, 470)
        ctx.scale(p, p)
        fill_rrect(ctx, -230, -42, 460, 84, 42, THEME['gold'])
        text(ctx, 'GONE AT 25', 0, 0, 50, '#111111')
        ctx.restore()


# ================================================================== S6 cold case
def scene6(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1150, [(0, '#16232b'), (1, '#24363f')])
    # window with blinds + skyline
    fill_rrect(ctx, 90, 300, 360, 330, 6, '#0a0f24')
    ctx.save()
    ctx.rectangle(90, 300, 360, 330)
    ctx.clip()
    skyline(ctx, t, 66, 630, '#121a3a', '#ffd56b', hmin=120, hmax=280)
    ctx.restore()
    for y in range(306, 630, 24):
        rect(ctx, 90, y, 360, 9, '#c9c3a8', 0.85)
    rrect(ctx, 90, 300, 360, 330, 6)
    ctx.set_line_width(10)
    col(ctx, '#5a4a3a')
    ctx.stroke()
    # ceiling fan
    cx_, cy_ = 540, 260
    line(ctx, cx_, 220, cx_, 250, 6, '#444')
    for k in range(4):
        a = t * 5 + k * PI / 2
        ctx.save()
        ctx.translate(cx_, cy_)
        ctx.scale(1, 0.18)
        ctx.rotate(a)
        fill_rrect(ctx, 0, -18, 190, 36, 16, '#5a3f2a')
        ctx.restore()
    fill_ellipse(ctx, cx_, cy_, 24, 12, '#333')
    # wall calendar flipping years
    yr = int(lerp(1997, 2023, ease((t - 0.1) / 2.3)))
    fill_rrect(ctx, 500, 330, 190, 220, 10, '#f5f1e6')
    rect(ctx, 500, 330, 190, 56, '#c1121f')
    text(ctx, 'YEAR', 595, 358, 28, '#ffffff')
    text(ctx, str(yr), 595, 450, 62, '#111111')
    flip = (t * 10) % 1.0 if t < 2.4 else 1
    if t < 2.4:
        poly(ctx, [(500, 386), (690, 386), (690, 386 + 164 * (1 - flip)), (500, 386 + 164 * (1 - flip))], '#e8e2d0')
    # corkboard
    fill_rrect(ctx, 730, 300, 280, 250, 8, '#b08655')
    for k, (px_, py_) in enumerate(((770, 340), (880, 330), (950, 420), (790, 450), (880, 470))):
        rect(ctx, px_, py_, 60, 70, '#efe9dc')
        fill_ellipse(ctx, px_ + 30, py_ + 30, 14, 16, '#555')
        fill_ellipse(ctx, px_ + 30, py_ - 4, 6, 6, '#c1121f')
    for a_, b_ in (((800, 336), (910, 326)), ((910, 326), (980, 416)), ((800, 446), (980, 416)), ((910, 466), (820, 446))):
        line(ctx, *a_, *b_, 3, '#c1121f')
    # TV
    tvx, tvy, tvw, tvh = 600, 600, 400, 300
    fill_rrect(ctx, tvx - 14, tvy - 14, tvw + 28, tvh + 28, 18, '#1a1a1a')
    ctx.save()
    ctx.rectangle(tvx, tvy, tvw, tvh)
    ctx.clip()
    if t < 2.5:
        rect(ctx, tvx, tvy, tvw, tvh, '#0b0f12')
        fill_ellipse(ctx, tvx + 80, tvy + 60, 60, 30, '#ffffff', 0.06)
    elif t < 2.75:
        rng = random.Random(int(t * 30))
        for i in range(200):
            rect(ctx, tvx + rng.uniform(0, tvw), tvy + rng.uniform(0, tvh), 10, 4,
                 rng.choice(['#ffffff', '#888888', '#333333']))
    else:
        vgrad(ctx, tvx, tvy, tvw, tvh, [(0, '#203a5a'), (1, '#0f1d30')])
        for i in range(6):
            rect(ctx, tvx + 20 + i * 64, tvy + 40, 40, 170, '#2a4a70', 0.6)
        draw_person(ctx, KEFFE, O_KEFFE_TV, tvx + 200, tvy + 560, 560, 'front', t, 'idle_talk', 'talk',
                    talk=True, upper_only=True, phase=0.4)
        rect(ctx, tvx, tvy + tvh - 60, tvw, 60, '#c1121f')
        text(ctx, '"KEFFE D" DAVIS • INTERVIEW', tvx + tvw / 2, tvy + tvh - 30, 24, '#ffffff')
        fill_rrect(ctx, tvx + 14, tvy + 14, 80, 30, 6, '#c1121f')
        text(ctx, 'LIVE', tvx + 54, tvy + 29, 20, '#ffffff')
    ctx.restore()
    # file boxes
    for k, (bx, by_) in enumerate(((60, 980), (210, 980), (130, 880))):
        fill_rrect(ctx, bx, by_, 150, 100, 6, '#c9a86b')
        rect(ctx, bx + 25, by_ + 30, 100, 40, '#ffffff')
        text(ctx, 'COLD CASE', bx + 75, by_ + 50, 18, '#c1121f')
    # floor
    rect(ctx, 0, 1080, W, H - 1080, '#2a2320')
    # detective behind desk (upper body), turns to the TV
    expr = 'serious' if t < 2.6 else 'shock'
    draw_person(ctx, DETECTIVE, O_DET, 380, 1430, 680, 'r', t, 'desk' if t < 2.6 else 'point', expr,
                gaze=(1, 0) if t > 2.6 else (0.2, 0.6))
    # desk
    fill_rrect(ctx, 40, 1150, 1000, 70, 10, '#5a3a22')
    rect(ctx, 60, 1220, 960, 300, '#4a2e1a')
    # lamp
    line(ctx, 880, 1150, 880, 1020, 8, '#2b2b2b')
    poly(ctx, [(820, 1020), (940, 1020), (910, 960), (850, 960)], '#2a6f4a')
    radial_glow(ctx, 880, 1060, 200, '#fff0b0', 0.25)
    # coffee mug with steam
    fill_rrect(ctx, 700, 1090, 60, 64, 8, '#ffffff')
    for k in range(3):
        sy_ = 1080 - ((t * 40 + k * 20) % 60)
        line(ctx, 715 + k * 15 + math.sin(t * 3 + k) * 6, sy_, 715 + k * 15, sy_ - 20, 4, '#ffffff', 0.4)
    # papers
    for k in range(3):
        ctx.save()
        ctx.translate(230 + k * 30, 1140)
        ctx.rotate(-0.1 + k * 0.08)
        rect(ctx, -60, -12, 120, 20, '#f5f1e6')
        ctx.restore()
    # memoir book pops on "book"
    if t > 6.3:
        p = ease_out_back(clamp((t - 6.3) / 0.4))
        ctx.save()
        ctx.translate(560, 1100)
        ctx.scale(p, p)
        ctx.rotate(-0.08)
        fill_rrect(ctx, -70, -95, 140, 190, 8, '#111111')
        rect(ctx, -70, -95, 18, 190, '#c1121f')
        text(ctx, 'MEMOIR', 10, -40, 26, THEME['gold'])
        text(ctx, '2019', 10, 10, 24, '#ffffff')
        ctx.restore()
    chip(ctx, 'COLD CASE • LAS VEGAS', 540, 1300, t, 0.2, bg='#0b0b0b', fg=THEME['gold'], size=28)


# ================================================================== S7 verdict
def scene7(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1200, [(0, '#3b2416'), (1, '#5c3a22')])
    for i in range(9):
        rect(ctx, 40 + i * 120, 260, 6, 900, '#2c1a0f', 0.6)
    # seal
    fill_ellipse(ctx, 300, 330, 70, 70, '#d4af37')
    fill_ellipse(ctx, 300, 330, 56, 56, '#1d3557')
    star(ctx, 300, 330, 30, 12, 5, -PI / 2, '#f5f5f5')
    # US flag
    fx0, fy0 = 830, 300
    line(ctx, fx0, fy0, fx0, 700, 6, '#c9a227')
    for k in range(7):
        wav = math.sin(t * 3 + k * 0.5) * 3
        rect(ctx, fx0 + 6, fy0 + k * 18 + wav, 150, 18, '#b22234' if k % 2 == 0 else '#ffffff')
    rect(ctx, fx0 + 6, fy0, 64, 54, '#3c3b6e')
    # judge bench
    judge_strike = 2.35
    draw_person(ctx, JUDGE, O_JUDGE, 540, 920, 520, 'front', t, 'gavel_once', 'serious', phase=judge_strike)
    fill_rrect(ctx, 300, 640, 480, 330, 8, '#6b4226')
    rect(ctx, 300, 640, 480, 30, '#8a5a35')
    fill_rrect(ctx, 470, 700, 140, 40, 6, '#d4af37')
    text(ctx, 'JUDGE', 540, 720, 24, '#3a2a00')
    if 0 <= t - judge_strike < 0.25:
        star(ctx, 640, 640, 60, 20, 8, 0, '#ffffff', 0.9)
    rect(ctx, 0, 1150, W, H - 1150, '#3a2416')
    # jury box left: 12 jurors
    rng = random.Random(77)
    for row in range(2):
        for i in range(6):
            P, O = crowd_person(rng)
            O['hat'] = None
            x = 70 + i * 52 + row * 20
            y = 1060 + row * 90
            draw_person(ctx, P, O, x, y, 250, 'r', t, 'stand', 'serious', phase=i + row, upper_only=True)
        fill_rrect(ctx, 30, 960 + row * 90, 360, 70 + (row * 30), 6, '#6b4226')
    text(ctx, 'JURY', 210, 1110, 26, '#f2c14e')
    # defense table right: Keffe D + lawyer facing judge (left)
    draw_person(ctx, LAWYER, O_LAWYER, 940, 1520, 560, 'l', t, 'stand', 'serious', phase=0.3, upper_only=True)
    draw_person(ctx, KEFFE, O_KEFFE_COURT, 720, 1540, 600, 'l', t, 'stand', 'sad' if t > 2.4 else 'serious',
                upper_only=True)
    fill_rrect(ctx, 520, 1240, 560, 60, 8, '#6b4226')
    rect(ctx, 540, 1300, 520, 120, '#4a2e1a')
    for k in range(2):
        rect(ctx, 600 + k * 220, 1225, 120, 18, '#f5f1e6')
    # gallery heads bottom
    rng = random.Random(8)
    for i in range(7):
        P, O = crowd_person(rng)
        draw_person(ctx, P, O, 70 + i * 160, 2050, 560, 'back', t, 'stand', 'neutral', phase=i)
    chip(ctx, 'LAS VEGAS COURTROOM • 2026', 540, 1180, t, 0.2, bg='#0b0b0b', fg=THEME['gold'], size=28)
    if t > 2.38:
        p = ease_out_back(clamp((t - 2.38) / 0.35))
        ctx.save()
        ctx.translate(560, 820)
        ctx.scale(p * 1.0, p * 1.0)
        ctx.rotate(-0.12)
        rrect(ctx, -250, -70, 500, 140, 18)
        ctx.set_line_width(12)
        col(ctx, '#d00000')
        ctx.stroke()
        text(ctx, 'GUILTY', 0, 0, 96, '#d00000')
        ctx.restore()


# ================================================================== S8 outro
def scene8(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#0b0b0b'), (0.6, '#2a0508'), (1, '#0b0b0b')])
    # rays
    for k in range(18):
        a = t * 0.3 + k * 2 * PI / 18
        ctx.move_to(540, 1020)
        ctx.line_to(540 + math.cos(a - 0.06) * 1400, 1020 + math.sin(a - 0.06) * 1400)
        ctx.line_to(540 + math.cos(a + 0.06) * 1400, 1020 + math.sin(a + 0.06) * 1400)
        ctx.close_path()
        col(ctx, THEME['gold'] if k % 2 else THEME['red'], 0.1)
        ctx.fill()
    # vinyl
    ctx.save()
    ctx.translate(540, 1020)
    ctx.rotate(t * 3)
    fill_ellipse(ctx, 0, 0, 280, 280, '#111111')
    for r in range(110, 280, 14):
        ctx.arc(0, 0, r, 0, 2 * PI)
        ctx.set_line_width(2)
        col(ctx, '#2a2a2a')
        ctx.stroke()
    ctx.arc(0, 0, 250, -0.6, -0.2)
    ctx.set_line_width(10)
    col(ctx, '#ffffff', 0.15)
    ctx.stroke()
    fill_ellipse(ctx, 0, 0, 100, 100, THEME['red'])
    fill_ellipse(ctx, 0, 0, 90, 90, THEME['gold'])
    text(ctx, 'gangsta', 0, -18, 30, '#111111')
    text(ctx, 'shorts', 0, 18, 30, '#c1121f')
    fill_ellipse(ctx, 0, 0, 8, 8, '#111')
    ctx.restore()
    # tonearm
    line(ctx, 900, 720, 820, 900, 12, '#c9ccd1')
    fill_ellipse(ctx, 900, 720, 26, 26, '#8a8f96')
    # equalizer bars bottom
    for i in range(16):
        hgt = 40 + 120 * abs(math.sin(t * 6 + i * 0.7)) * (0.6 + 0.4 * math.sin(t * 2 + i))
        rect(ctx, 80 + i * 58, 1780 - hgt, 40, hgt, THEME['gold'] if i % 2 else THEME['red'])
    # sparkles
    rng = random.Random(4)
    for i in range(24):
        x = rng.uniform(80, 1000)
        y = rng.uniform(260, 1750)
        sparkle(ctx, x, y, 8 + 8 * abs(math.sin(t * 3 + i)), '#fff3b0', 0.9)
    # end line
    lines = [('Stay tuned to', '#ffffff', 60), ('gangstashorts', THEME['gold'], 96),
             ('for more Hip Hop', '#ffffff', 60), ("legends' stories!", '#ff4d6d', 66)]
    for k, (s, c, sz) in enumerate(lines):
        p = ease_out_back(clamp((t - 0.1 - k * 0.15) / 0.45))
        ctx.save()
        ctx.translate(540, 330 + k * 105)
        ctx.scale(p, p)
        text(ctx, s, 0, 0, sz, c, outline='#000000', ow=7, shadow=True)
        ctx.restore()


SLIDES = [
    dict(name='01_hook', title='DID YOU KNOW?', start=0.0, end=9.32, fn=scene1, trivia=True),
    dict(name='02_fight_night', title='FIGHT NIGHT', start=9.32, end=19.62, fn=scene2),
    dict(name='03_caught_on_camera', title='CAUGHT ON CAMERA', start=19.62, end=26.75, fn=scene3),
    dict(name='04_red_light', title='THE RED LIGHT', start=26.75, end=36.9, fn=scene4),
    dict(name='05_six_days', title='SIX DAYS', start=36.9, end=42.7, fn=scene5),
    dict(name='06_cold_case', title='COLD CASE', start=42.7, end=49.8, fn=scene6),
    dict(name='07_the_verdict', title='THE VERDICT', start=49.8, end=54.35, fn=scene7),
    dict(name='08_stay_tuned', title='STAY TUNED', start=54.35, end=59.0, fn=scene8),
]

# flush border: the picture is shrunk to sit inside a border that runs from the frame edge
LOOP_BORDER = 'flush'
FIT_SCALE = 0.76
TITLE_Y = 300
BADGE_POS = (858, 300)
