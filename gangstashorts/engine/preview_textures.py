import cairo, sys
import engine as B
OUT = sys.argv[1]
Wd, Hd = 2200, 1250
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, Wd, Hd)
ctx = cairo.Context(surf)
B.vgrad(ctx, 0, 0, Wd, Hd, [(0, '#2a1b3d'), (1, '#120c1c')])
def O(**kw):
    tex = kw.pop('tex', {}); heels = kw.pop('heels', False); hood = kw.pop('hood', False)
    o = B.outfit(**kw); o['tex'] = tex; o['heels'] = heels; o['hood'] = hood
    return o
tup = B.Person('#8a5a3b', 'bald', facial='goatee', lashes=True, earrings='hoop_gold', brow=1.25, eye='#2e1a0f')
em = B.Person('#f0c8a8', 'buzz', '#e9d38c', facial='stubble', beard_color='#c8a66a', eye='#3a6ea5', build=1.05)
ri = B.Person('#b37a4c', 'long_sidepart', '#1a1110', female=True, lashes=True, earrings='hoop_gold', eye='#5a7a3a')
jz = B.Person('#5a3424', 'edgeup', '#0d0907', facial='stubble', build=1.1)
sg = B.Person('#4a2a1c', 'bald', facial='goatee', build=1.55)
cast = [
 ('Tupac: paisley bandana, leather jacket, denim', tup, O(shirt='#f5f5f5', jacket='#1b1b1b', pants='#3b5b8a', shoes='#c1121f', chain='gold', pendant='TUPAC', hat=('bandana_front', '#1d3557'), tex={'jacket': 'leather', 'pants': 'denim'}), 'power', 880),
 ('Eminem: bleached-blond buzz, hoodie, denim', em, O(shirt='#8d939b', pants='#2f4f7f', shoes='#ffffff', sole='#c1121f', chain='silver', pendant='EMINEM', sleeves='long', watch=True, tex={'shirt': 'hoodie', 'pants': 'denim'}, hood=True), 'stand', 860),
 ('Rihanna: side-part hair, satin dress, heels', ri, O(shirt='#7a1f3d', pants='#111', shoes='#111', dress='#7a1f3d', chain='gold', pendant='RIHANNA', tex={'dress': 'satin', 'shirt': 'satin'}, heels=True), 'hip', 850),
 ('Jay-Z: edge-up, cap seams, wool blazer', jz, O(shirt='#111111', jacket='#2b2b2b', pants='#1a1a1a', shoes='#ffffff', chain='gold', pendant='JAY-Z', watch=True, hat=('cap', '#1d1d1d'), tex={'jacket': 'wool', 'pants': 'wool'}), 'stand', 930),
 ('Suge: tracksuit side stripes', sg, O(shirt='#c1121f', pants='#c1121f', shoes='#111111', tag='SUGE', sleeves='long', tex={'pants': 'track', 'shirt': 'track'}), 'stand', 930),
]
for k, (lab, P, o, act, h) in enumerate(cast):
    x = 230 + k * 435
    B.draw_person(ctx, P, o, x, 1080, h, 'front', 1.2, act, 'neutral')
    for j, part in enumerate(lab.split(': ')):
        B.text(ctx, part, x, 1140 + j * 44, 30 if j == 0 else 22, '#ff3d8b' if j == 0 else '#ffffff')
surf.write_to_png(OUT)
