import cairo, sys
from engine import *
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
vgrad(c,0,0,W,H,[(0,'#2a1b4a'),(1,'#7a3b69')])
TUP=Person('#8a5a3b','bald',facial='goatee',lashes=True,earrings='hoop_gold',brow=1.25)
SUGE=Person('#4a2a1c','bald',facial='goatee',build=1.5)
KD=Person('#4f2c1d','gray_short','#cfcfcf',facial='gray_beard',beard_color='#d8d8d8',age=60,glasses=True)
draw_person(c,TUP,outfit(shirt='#111111',jacket='#f5f5f5',pants='#111',shoes='#d62828',chain='gold',pendant='TUPAC',watch=True),270,900,720,'front',1.0,'stand','neutral')
draw_person(c,SUGE,outfit(shirt='#c1121f',pants='#7a0010',shoes='#111',tag='SUGE',sleeves='long'),760,900,760,'l',1.0,'idle_talk','serious')
draw_person(c,KD,outfit(shirt='#5d6b7a',pants='#3a4450',shoes='#222',tag='KEFFE D',sleeves='long',collar=True),220,1800,700,'r',0.2,'stand','sad')
rng=random.Random(3)
for i in range(4):
    P,O=crowd_person(rng); draw_person(c,P,O,560+i*130,1800,420,['front','back','l','r'][i],0.3,['cheer','walk','clap','candle'][i],'happy' if i!=1 else 'neutral')
P,O=crowd_person(rng)
s.write_to_png(sys.argv[1])
