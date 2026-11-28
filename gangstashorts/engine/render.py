"""Render slides: python3 render.py <project_dir> [preview|video] [slide_index...]"""
import sys, os, json, subprocess, importlib, math
import cairo
from multiprocessing import Pool
from engine import *

PROJ = sys.argv[1]
MODE = sys.argv[2] if len(sys.argv) > 2 else 'video'
ONLY = [int(x) for x in sys.argv[3:]]
SC = importlib.import_module(os.environ.get('SCENES', 'scenes_tupac'))
WORDS = json.load(open(os.path.join(PROJ, 'words.json')))
LINES = build_sub_lines(WORDS)


def frame(ctx, sl, t, subs=True):
    TITLE_Y['y'] = getattr(SC, 'TITLE_Y', 150)
    tg = sl['start'] + t
    fit = getattr(SC, 'FIT_SCALE', None)
    FLUSH['sy'] = int(round(H / 2 * (1 - fit))) if fit else 90
    ctx.save()
    if fit:
        # shrink the whole picture so it sits inside the flush border
        ctx.translate(W / 2 * (1 - fit), H / 2 * (1 - fit))
        ctx.scale(fit, fit)
    sl['fn'](ctx, t, tg)
    ctx.restore()
    border(ctx, tg, loop_text=getattr(SC, 'LOOP_BORDER', False))
    title_bar(ctx, sl['title'], t)
    if sl.get('trivia'):
        trivia_badge(ctx, t, *getattr(SC, 'BADGE_POS', (150, 158)))
    # slide fade-in from black
    if t < 0.12 and sl['start'] > 0:
        rect(ctx, 0, 0, W, H, '#000000', 1 - t / 0.12)
    if subs:
        subtitles(ctx, WORDS, LINES, tg)


def render_slide(i):
    sl = SC.SLIDES[i]
    out = os.path.join(PROJ, 'slides', f"{getattr(SC, 'PREFIX', 'gangstashorts_tupac_death')}_slide{sl['name']}.mp4")
    n = int(round((sl['end'] - sl['start']) * FPS))
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra',
                          '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium',
                          '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out],
                         stdin=subprocess.PIPE)
    for f in range(n):
        ctx.save()
        ctx.set_operator(cairo.OPERATOR_SOURCE)
        rect(ctx, 0, 0, W, H, '#000000')
        ctx.restore()
        frame(ctx, sl, f / FPS)
        surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close()
    p.wait()
    return out, n


def preview(i, times):
    sl = SC.SLIDES[i]
    outs = []
    for t in times:
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        ctx = cairo.Context(surf)
        rect(ctx, 0, 0, W, H, '#000000')
        frame(ctx, sl, t)
        fn = os.path.join(PROJ, 'preview', f'p{i + 1}_{t:.1f}.png')
        surf.write_to_png(fn)
        outs.append(fn)
    return outs


if __name__ == '__main__':
    idx = ONLY or list(range(len(SC.SLIDES)))
    if MODE == 'preview':
        os.makedirs(os.path.join(PROJ, 'preview'), exist_ok=True)
        for i in idx:
            sl = SC.SLIDES[i]
            d = sl['end'] - sl['start']
            print(preview(i, [d * 0.25, d * 0.8]))
    else:
        os.makedirs(os.path.join(PROJ, 'slides'), exist_ok=True)
        with Pool(4) as pool:
            for out, n in pool.imap_unordered(render_slide, idx):
                print(out, n, flush=True)
