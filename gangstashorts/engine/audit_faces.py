"""Scan every Nth frame of a project's slides for text covering a face. usage: SCENES=... python3 audit_faces.py <proj> [step]"""
import sys, os, json, importlib, cairo
import engine as E
from render import frame, SC
step = float(sys.argv[2]) if len(sys.argv) > 2 else 0.25
E.AUDIT['on'] = True
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, E.W, E.H)
found = {}
safe = {}
for i, sl in enumerate(SC.SLIDES):
    t = 0.0
    while t < sl['end'] - sl['start']:
        ctx = cairo.Context(surf)
        E.FACE_BOXES.clear(); E.TEXT_HITS.clear(); E.SAFE_HITS.clear()
        frame(ctx, sl, t)
        for txt in set(E.SAFE_HITS):
            safe.setdefault((sl['name'], txt), 0)
            safe[(sl['name'], txt)] += 1
        for txt, fb in E.TEXT_HITS:
            key = (sl['name'], txt)
            found.setdefault(key, []).append(round(t, 2))
        t += step
for (name, txt), ts in sorted(found.items()):
    print(f"{name:<26} '{txt}'  t={ts[0]}..{ts[-1]}s ({len(ts)} frames)")
print('TOTAL', len(found))
print('--- outside the cross-platform safe zone ---')
for (name, txt), n in sorted(safe.items()):
    print(f"{name:<26} '{txt}' ({n} frames)")
print('SAFE-ZONE ISSUES', len(safe))
