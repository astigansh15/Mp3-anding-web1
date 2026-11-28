import cairo, sys, math
import engine as B
OUT = sys.argv[1]
Wd, Hd = 2400, 2300
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, Wd, Hd)
ctx = cairo.Context(surf)
B.vgrad(ctx, 0, 0, Wd, Hd, [(0, '#2a1b3d'), (1, '#120c1c')])
def O(**kw):
    ex = {k: kw.pop(k) for k in ('tex', 'heels', 'hood', 'hood_up', 'acc') if k in kw}
    o = B.outfit(**kw); o.update({'tex': {}, 'acc': ()}); o.update(ex); return o
em = B.Person('#f0c8a8', 'buzz', '#e9d38c', facial='stubble', beard_color='#c8a66a', eye='#3a6ea5', build=1.05)
jz = B.Person('#5a3424', 'edgeup', '#0d0907', facial='stubble', build=1.1)
sg = B.Person('#4a2a1c', 'bald', facial='goatee', build=1.55)
lr = B.Person('#4a2a1c', 'bald', facial='goatee', beard_color='#9a9a9a', glasses=True, build=1.15)
tp = B.Person('#8a5a3b', 'bald', facial='goatee', lashes=True, earrings='hoop_gold', brow=1.25, eye='#2e1a0f')
row1 = [
 ('Eminem', 'hoodie UP', em, O(shirt='#8d939b', pants='#2f4f7f', shoes='#fff', sole='#c1121f', chain='silver', pendant='EMINEM', sleeves='long', tex={'shirt': 'hoodie', 'pants': 'denim'}, hood_up=True), 'stand', 'serious'),
 ('Eminem', 'cap REVERSED', em, O(shirt='#f1f1f1', pants='#2f4f7f', shoes='#fff', sole='#c1121f', chain='silver', pendant='EMINEM', hat=('cap_back', '#111'), tex={'pants': 'denim'}), 'mic', 'talk'),
 ('Jay-Z', 'cap TILTED + shades', jz, O(shirt='#f1f1f1', jacket='#2b2b2b', pants='#1a1a1a', shoes='#fff', chain='gold', pendant='JAY-Z', hat=('cap_tilt', '#1d3557'), acc=('shades',), tex={'jacket': 'wool'}), 'stand', 'happy'),
 ('Suge Knight', 'shades + cigar', sg, O(shirt='#c1121f', pants='#c1121f', shoes='#111', tag='SUGE', sleeves='long', acc=('shades', 'cigar'), tex={'pants': 'track', 'shirt': 'track'}), 'stand', 'serious'),
 ('L.A. Reid', 'prescription glasses', lr, O(shirt='#e8e8e8', jacket='#5a1a2a', pants='#222', shoes='#111', tag='L.A. REID', tie='#111', tex={'jacket': 'wool'}), 'stand', 'neutral'),
]
B.text(ctx, 'HOW THEY WEAR IT', 60, 70, 56, '#ff3d8b', align='left')
for k, (nm, lab, P, o, act, ex) in enumerate(row1):
    x = 240 + k * 480
    B.draw_person(ctx, P, o, x, 1060, 860, 'front', 1.3, act, ex, talk=(ex == 'talk'))
    B.text(ctx, nm, x, 1110, 34, '#ff3d8b'); B.text(ctx, lab, x, 1155, 26, '#ffffff')
# reaction sequence (generic man, non-graphic)
B.text(ctx, 'ACCURATE ACTION: shot reaction, non-graphic (no blood, no gore)', 60, 1260, 46, '#ff3d8b', align='left')
gm = B.Person('#8d5524', 'fade', '#120c08', facial='goatee', build=1.05)
go = O(shirt='#f5f5f5', pants='#2b2d42', shoes='#fff', tex={'pants': 'denim'})
seq = [('1. standing', 'stand', 'neutral'), ('2. flinch', 'flinch', 'shock'), ('3. clutches chest, knees buckle', 'clutch', 'pain')]
for k, (lab, act, ex) in enumerate(seq):
    x = 240 + k * 480
    B.draw_person(ctx, gm, go, x, 2150, 760, 'front', 1.0, act, ex)
    B.text(ctx, lab, x, 2220, 28, '#ffffff')
# 4. collapses: lying on the ground, scene dims (respectful cut)
B.rect(ctx, 1460, 1320, 920, 940, '#000000', 0.35)
B.line(ctx, 1480, 2150, 2360, 2150, 4, '#ffffff', 0.15)
B.draw_person(ctx, gm, go, 1560, 2120, 720, 'front', 1.0, 'slump', 'pain', rot=1.5)
B.rect(ctx, 1460, 1320, 920, 940, '#000000', 0.25)
B.text(ctx, '4. collapses, scene dims and cuts away', 1920, 2220, 28, '#ffffff')
surf.write_to_png(OUT)
