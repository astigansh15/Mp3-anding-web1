import cairo, sys
import engine as B
OUT = sys.argv[1]
Wd, Hd = 2400, 1300
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, Wd, Hd); ctx = cairo.Context(surf)
B.vgrad(ctx, 0, 0, Wd, Hd, [(0, '#2a1b3d'), (1, '#120c1c')])
def O(**kw):
    ex = {k: kw.pop(k) for k in ('tex', 'heels', 'hood', 'hood_up', 'acc', 'fit') if k in kw}
    o = B.outfit(**kw); o.update({'tex': {}, 'acc': (), 'fit': 'regular'}); o.update(ex); return o
em = B.Person('#f0c8a8', 'buzz', '#5a3b22', facial='stubble', beard_color='#6b4a2b', eye='#3a6ea5', build=1.05)
pr = B.Person('#5a3424', 'buzz', '#0d0907', facial='beard', beard_color='#120c08', build=1.3)
tp = B.Person('#8a5a3b', 'bald', facial='goatee', lashes=True, earrings='hoop_gold', brow=1.25, eye='#2e1a0f')
jz = B.Person('#5a3424', 'edgeup', '#0d0907', facial='stubble', build=1.1)
cast = [
 ('Proof, 1990s', 'BAGGY: XXL tee, wide jeans stacked', pr, O(shirt='#2a6f97', pants='#2f4a72', shoes='#fff', sole='#c1121f', tag='PROOF', hat=('cap_back', '#111'), tex={'pants': 'denim'}, fit='baggy'), 'stand'),
 ('Eminem, 1990s', 'BAGGY: oversized tee, baggy jeans', em, O(shirt='#e9e9e9', pants='#3a5a8a', shoes='#fff', tag='EMINEM', tex={'pants': 'denim'}, fit='baggy'), 'stand'),
 ('Tupac, 1996', 'BAGGY: loose jeans, open jacket', tp, O(shirt='#f5f5f5', jacket='#151515', pants='#2f4a72', shoes='#c1121f', chain='gold', pendant='TUPAC', hat=('bandana_front', '#1d3557'), tex={'jacket': 'leather', 'pants': 'denim'}, fit='baggy'), 'power'),
 ('Eminem, 2010', 'FITTED: slim jeans, fitted hoodie', em, O(shirt='#8d939b', pants='#2f4f7f', shoes='#fff', sole='#c1121f', tag='EMINEM', sleeves='long', tex={'shirt': 'hoodie', 'pants': 'denim'}, hood=True, fit='slim'), 'stand'),
 ('Jay-Z, 2005', 'TAILORED: blazer, fitted trousers', jz, O(shirt='#111', jacket='#2b2b2b', pants='#1a1a1a', shoes='#fff', chain='gold', pendant='JAY-Z', hat=('cap', '#1d1d1d'), tex={'jacket': 'wool', 'pants': 'wool'}, fit='slim'), 'stand'),
]
for k, (nm, lab, P, o, act) in enumerate(cast):
    x = 240 + k * 480
    B.draw_person(ctx, P, o, x, 1120, 900, 'front', 1.2, act, 'neutral')
    B.text(ctx, nm, x, 1180, 34, '#ff3d8b'); B.text(ctx, lab, x, 1225, 24, '#ffffff')
surf.write_to_png(OUT)
