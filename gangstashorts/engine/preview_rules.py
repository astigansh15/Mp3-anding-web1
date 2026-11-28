import cairo, math, sys
import engine_v2_backup as A   # before
import engine as B             # after
OUT = sys.argv[1]
Wd, Hd = 2000, 2350
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, Wd, Hd)
ctx = cairo.Context(surf)
B.vgrad(ctx, 0, 0, Wd, Hd, [(0, '#2a1b3d'), (1, '#120c1c')])

def cast(M, after):
    tup = M.Person('#8a5a3b', 'bald', facial='goatee', lashes=True, earrings='hoop_gold', brow=1.25, eye='#2e1a0f', build=1.0)
    em = M.Person('#f0c8a8', 'buzz' if after else 'short', '#5a3b22', facial='stubble', beard_color='#6b4a2b', eye='#3a6ea5', build=1.05)
    ri = M.Person('#b37a4c', 'long_sidepart' if after else 'long', '#1a1110', female=True, lashes=True, earrings='hoop_gold', eye='#5a7a3a')
    jz = M.Person('#5a3424', 'edgeup' if after else 'short', '#0d0907', facial='stubble', build=1.1)
    sg = M.Person('#4a2a1c', 'bald', facial='goatee', build=1.55)
    return [
        ('TUPAC', tup, M.outfit(shirt='#f5f5f5', jacket='#151515', pants='#20232a', shoes='#c1121f', chain='gold', pendant='TUPAC', hat=('bandana_front', '#1d3557') if after else None), 'stand' if not after else 'power', 640),
        ('EMINEM', em, M.outfit(shirt='#e9e9e9', pants='#1d3557', shoes='#ffffff', sole='#c1121f', chain='silver', pendant='EMINEM', watch=True, sleeves='short'), 'stand', 625),
        ('RIHANNA', ri, M.outfit(shirt='#7a1f3d', pants='#111', shoes='#111', dress='#7a1f3d', chain='gold', pendant='RIHANNA'), 'hip' if after else 'stand', 620),
        ('JAY-Z', jz, M.outfit(shirt='#111111', jacket='#2b2b2b', pants='#1a1a1a', shoes='#ffffff', chain='gold', pendant='JAY-Z', watch=True), 'stand', 690),
        ('SUGE', sg, M.outfit(shirt='#c1121f', pants='#6d0a12', shoes='#111111', tag='SUGE', sleeves='long'), 'stand', 690),
    ]

def row(M, after, y, label):
    B.text(ctx, label, 60, y - 720, 54, '#ff3d8b' if after else '#c9d0da', align='left')
    for k, (nm, P, O, act, h) in enumerate(cast(M, after)):
        if after and nm == 'RIHANNA':
            O['heels'] = True
        x = 230 + k * 385
        M.draw_person(ctx, P, O, x, y, h, 'front', 1.2, act, 'neutral')

row(A, False, 820, 'BEFORE')
row(B, True, 1600, 'AFTER: body curves + male/female hair + signature hair')
# silhouettes (after)
B.text(ctx, 'AFTER: thumbnail silhouettes (no faces)', 60, 1665, 46, '#ff3d8b', align='left')
for k, (nm, P, O, act, h) in enumerate(cast(B, True)):
    if nm == 'RIHANNA':
        O['heels'] = True
    sw, sh = 700, 800
    s2 = cairo.ImageSurface(cairo.FORMAT_ARGB32, sw, sh)
    c2 = cairo.Context(s2)
    fc = {'EMINEM': 'r', 'JAY-Z': 'l'}.get(nm, 'front')
    if nm in ('EMINEM', 'JAY-Z'):
        O = dict(O); O['hat'] = ('cap', '#111')
    B.draw_person(c2, P, O, sw / 2, sh - 10, h * 0.85, fc, 1.2, act if nm != 'EMINEM' else 'mic', 'neutral')
    x = 230 + k * 385
    ox, oy = x - sw / 2, 2320 - (sh - 10)
    for r in (8, 4):
        for j in range(12):
            a = j * 2 * math.pi / 12
            ctx.save(); ctx.translate(ox + math.cos(a) * r, oy + math.sin(a) * r)
            B.col(ctx, '#ff3d8b', 0.12); ctx.mask_surface(s2, 0, 0); ctx.restore()
    ctx.save(); B.col(ctx, '#0a0710'); ctx.mask_surface(s2, ox, oy); ctx.restore()
    B.text(ctx, nm, x, 1735, 32, '#ffffff')
surf.write_to_png(OUT)
