"""Build the gangstashorts download hub from videos.json + site/files. Latest video first."""
import os, json, html, re

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ROOT, os.environ.get('HUB_SITE', 'site'))
F = os.path.join(SITE, 'files')
VIDS = json.load(open(os.path.join(ROOT, 'videos.json')))
if os.environ.get('HUB_PREFIXES'):
    _keep = os.environ['HUB_PREFIXES'].split(',')
    VIDS = [v for v in VIDS if v['prefix'] in _keep]
elif os.environ.get('HUB_EXCLUDE'):
    _drop = os.environ['HUB_EXCLUDE'].split(',')
    VIDS = [v for v in VIDS if v['prefix'] not in _drop]
HUB_NOTE = os.environ.get('HUB_NOTE', '')
old = open(os.path.join(ROOT, 'tupac-death/site/index.html')).read()
STYLE = old[old.index('<style>'):old.index('</style>') + 8]
STYLE = STYLE.replace('</style>', '''
details.prev { border:1px solid var(--line); border-radius:16px; padding:14px 16px; background:#120d0b; }
details.prev > summary { cursor:pointer; font-weight:700; font-size:16px; }
details.prev[open] > summary { margin-bottom:18px; }
.vid { display:grid; gap:28px; }
h3.vh { font-family:var(--display); font-weight:400; font-size:30px; margin:0; text-wrap:balance; }
section.plat { border:1px solid var(--line); border-radius:16px; padding:16px; background:#140e0c; }
.field { display:grid; gap:6px; }
.flabel { font-family:var(--mono); font-size:12px; text-transform:uppercase; letter-spacing:.08em; color:var(--gold); }
h3.vh em { font-style:normal; color:var(--gold); }
</style>''')


def size(n):
    b = os.path.getsize(os.path.join(F, n))
    return f"{b / 1e6:.1f} MB" if b > 1e5 else f"{b / 1e3:.0f} KB"


def esc(s):
    return html.escape(s)


def files_for(v):
    p = v['prefix']
    slides = sorted(x for x in os.listdir(F) if x.startswith(p + '_slide'))
    def row(name, typ, desc):
        return dict(name=name, type=typ, desc=desc, size=size(name), path='files/' + name)
    def slide_label(s):
        core = s[len(p) + 6:-4]
        return 'Slide ' + core[:2] + ' · ' + core[3:].replace('_', ' ')
    return [
        ('1', 'Video', [row(f'{p}_FINAL.mp4', f"MP4 video · {v.get('res', '1080×1920')} · {v['duration']} · with narration" + (' + beat' if v.get('beat') else ''), 'Finished video, ready to upload')]
         + [row(s, f"MP4 video · {v.get('res', '1080×1920')} · silent", slide_label(s)) for s in slides]
         + [row(f'{p}_silent_combined.mp4', f"MP4 video · {v.get('res', '1080×1920')} · {v['duration']} · no audio", 'All slides combined, silent')]),
        ('2', 'Thumbnails', [row(f'{p}_thumbnail_vertical_1080x1920.jpg', 'JPG image · 1080×1920', 'Vertical thumbnail (Shorts / Reels / TikTok cover)')]
         + ([row(f'{p}_thumbnail_horizontal_3840x2160.jpg', 'JPG image · 3840×2160 (4K)', 'Horizontal thumbnail (YouTube / Facebook)')]
            if os.path.exists(os.path.join(F, f'{p}_thumbnail_horizontal_3840x2160.jpg')) else [])),
        ('3', 'Narration', [row(f'{p}_narration_audio.mp4', f"M4A audio in MP4 · {v['narr_dur']}", 'Narration audio (Sulafat voice)'),
                            row(f'{p}_script.txt', 'Text', f"Script, {v['words']} words"),
                            row(f'{p}_transcript_notes.txt', 'Text', 'Transcript notes: fixes, slide timing, word timestamps'),
                            row(f'{p}_subtitles_srt.txt', 'Text (SRT format)', 'Subtitle file: rename to .srt to use')]),
        ('4', 'Copy', [row(f'{p}_copy.txt', 'Text', 'TikTok, Facebook Reels and YouTube Shorts copy (title, description, hashtags)')]),
        ('5', 'Songs', ([row(f'{p}_background_beat_audio.mp4', 'M4A audio in MP4 · original instrumental', 'Background beat on its own (no vocals, no samples)')]
                        if os.path.exists(os.path.join(F, f'{p}_background_beat_audio.mp4')) else [])
                       + [row(f'{p}_songs.txt', 'Text', 'Background beat notes + optional in-app song picks')]),
    ]


PLAT = (('tiktok', 'TikTok'), ('facebook', 'Facebook Reels'), ('youtube', 'YouTube Shorts'))


def platform_copy(v):
    out = []
    for key, label in PLAT:
        c = v['copy'][key]
        fields = [('Title', c['title']), ('Description', c['desc']), ('Hashtags', c['tags'])]
        if key == 'tiktok':
            fields = [('Caption: title + description + hashtags', f"{c['title']}\n\n{c['desc']}\n\n{c['tags']}")]
        extra = f' · {len(c["title"])}/100 characters' if key == 'youtube' else ''
        rows = ''.join(f'''<div class="field"><div class="flabel">{lab}{extra if lab == 'Title' else ''}</div><pre class="copy">{esc(val)}</pre>
<div class="row"><button class="dl js-copy" type="button">{'Copy all' if key == 'tiktok' else 'Copy ' + lab.lower()}</button><span class="status" role="status"></span></div></div>''' for lab, val in fields)
        out.append(f'''<section class="plat">
  <h2><span class="n">4</span>{label}</h2>{rows}
</section>''')
    return '\n'.join(out)


def video_block(v, i):
    p = v['prefix']
    vid = f'v{i}'
    src = open(os.path.join(F, f'{p}_sources.txt')).read()
    srcs = [l[2:] for l in src.split('FACTS TO DOUBLE-CHECK')[0].splitlines() if l.startswith('- ')]
    facts = [l.split('. ', 1)[1] for l in src.split('FACTS TO DOUBLE-CHECK')[1].strip().splitlines() if l[:1].isdigit()]
    fsz = size(f'{p}_FINAL.mp4')
    data = json.dumps([dict(num=a, title=b, files=c) for a, b, c in files_for(v)]).replace('<', '\\u003c')
    def link(s):
        t, u = s.rsplit(': ', 1)
        return f'<li><a href="{esc(u)}" target="_blank" rel="noopener">{esc(t)}</a></li>'
    return f'''
<div class="vid" data-vid="{vid}">
<div class="hero">
  <video src="files/{p}_FINAL.mp4" poster="files/{p}_poster.jpg" controls playsinline preload="none"></video>
  <div class="side">
    <button class="big js-save" type="button" data-path="files/{p}_FINAL.mp4" data-name="{p}_FINAL.mp4">⬇ Download finished video ({fsz})</button>
    <div class="status" role="status"></div>
    <div class="muted">{p}_FINAL.mp4 · MP4 · 1080×1920 · {v['duration']} · {'narration + original beat mixed in' if v.get('beat') else 'narration mixed in, no music'}</div>
    <div class="note">{"The background beat is original (no vocals, no samples), so it's safe to post as is. If you add a song in-app, mute or lower the beat." if v.get('beat') else "Add music inside Facebook, TikTok or YouTube from their licensed library. Don't bake it into the MP4, or the video can get muted or demonetized."}</div>
  </div>
</div>
<div class="js-sections" data-files="{esc(data)}"></div>
{platform_copy(v)}
<section>
  <h2><span class="n">5</span>Songs</h2>
  <div class="songs">{''.join(f'<div class="song"><div class="when">{esc(w)}</div><div class="t">"{esc(t)}" by {esc(a)}</div><div class="why">{esc(y)}</div></div>' for w, t, a, y in v['songs'])}</div>
  <div class="note">{"The first row is the beat already in the video. The others are optional picks from each app's licensed library." if v.get('beat') else "Pick these from each app's licensed music library when you post. Keep the music at about 10–15% volume under the narration."}</div>
</section>
<section>
  <h2><span class="n">3</span>Listen to the narration</h2>
  <audio controls preload="none" src="files/{p}_narration.mp3"></audio>
</section>
<section>
  <h2>Double-check these</h2>
  <ol>{''.join('<li>' + esc(f) + '</li>' for f in facts)}</ol>
</section>
<section>
  <h2>Sources</h2>
  <ul>{''.join(link(s) for s in srcs)}</ul>
</section>
</div>'''


def channel_kit():
    names = [('gangstashorts_channel_logo_800x800.png', 'PNG image · 800×800', 'Profile picture (YouTube crops it to a circle)'),
             ('gangstashorts_channel_logo_800x800.jpg', 'JPG image · 800×800', 'Same logo as JPG, for TikTok / Facebook profile'),
             ('gangstashorts_channel_banner_2560x1440.jpg', 'JPG image · 2560×1440', 'YouTube banner (text inside the safe area for all devices)'),
             ('gangstashorts_channel_watermark_150x150.png', 'PNG image · 150×150 · transparent', 'Video watermark (Branding → Video watermark)'),
             ('gangstashorts_channel_text.txt', 'Text', 'Channel name, handles, description, keywords, links + checklist'),
             ('gangstashorts_MASTER_RULES.txt', 'Text (Markdown)', 'MASTER RULES: every current gangstashorts rule in one file'),
             ('gangstashorts_rules_log.txt', 'Text (Markdown)', 'Rule log: every rule addition, dated'),
             ('gangstashorts_GROWTH_LOG.txt', 'Text (Markdown)', 'Growth log: channel stats after every post + monetization targets'),
             ('gangstashorts_POSTING_QUEUE.txt', 'Text (Markdown)', 'Posting schedule: what goes out when, on all 3 platforms')]
    rows = [dict(name=n, type=t, desc=d, size=size(n), path='files/' + n) for n, t, d in names if os.path.exists(os.path.join(F, n))]
    if not rows:
        return ''
    data = json.dumps([dict(num='★', title='Channel kit', files=rows)]).replace('<', '\\u003c')
    txt = open(os.path.join(F, 'gangstashorts_channel_text.txt')).read()
    desc = txt.split('==================================================\n3)')[1].split('==================================================\n', 1)[1].split('\n==================================================\n4)')[0].strip()
    kw = txt.split('==================================================\n4)')[1].split('==================================================\n', 1)[1].split('\n==================================================\n5)')[0].strip()
    return f'''<div class="vid" data-vid="kit">
<h2>Channel kit + master rules</h2>
<div class="muted" style="margin-bottom:12px">YouTube Studio → Customization → Profile. Name: <b>gangstashorts</b> · Handle: <b>@gangstashorts</b> (or the next free one in the text file)</div>
<div class="js-sections" data-files="{esc(data)}"></div>
<section><h2>Channel description</h2><pre class="copy" style="white-space:pre-wrap">{esc(desc)}</pre></section>
<section><h2>Channel keywords</h2><pre class="copy" style="white-space:pre-wrap">{esc(kw)}</pre></section>
</div>'''


def schedule_block():
    sp = os.path.join(ROOT, 'schedule.json')
    if not os.path.exists(sp):
        return ''
    data = json.dumps(json.load(open(sp))).replace('<', '\\u003c')
    return f'''<div class="vid" id="sched"><h2>Posting schedule</h2>
<div class="muted" style="margin-bottom:10px">Shown in <b>your phone's current time zone</b> (<span id="tzname"></span>). It updates automatically if you travel.</div>
<div id="schedrows"></div></div>
<script>(function(){{const d={data};const tz=Intl.DateTimeFormat().resolvedOptions().timeZone;document.getElementById('tzname').textContent=tz;
const now=Date.now();const f=new Intl.DateTimeFormat(undefined,{{weekday:'short',month:'short',day:'numeric',hour:'numeric',minute:'2-digit'}});
document.getElementById('schedrows').innerHTML=d.map(x=>{{const t=new Date(x.utc);const done=t.getTime()<now;return '<div style="display:flex;justify-content:space-between;gap:12px;padding:8px 0;border-top:1px solid rgba(127,127,127,.25)"><span>'+(done?'✅ ':'🕒 ')+x.title.replace(/&/g,'&amp;').replace(/</g,'&lt;')+'</span><b style="white-space:nowrap">'+f.format(t)+'</b></div>';}}).join('');}})();</script>'''


latest, earlier = VIDS[0], VIDS[1:]
body = f'''<title>gangstashorts Download Hub</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="artifact-thumbnail" href="thumb.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@400;600;700&family=JetBrains+Mono:wght@500&display=swap">
{STYLE}
<div class="wrap">
<header>
  <div class="eyebrow">gangstashorts · latest video · {esc(latest['date'])}</div>
  <h1>{latest['headline']}</h1>
  <div class="meta">{esc(latest['meta'])}</div>
  {HUB_NOTE}
  <div class="expiry">Links on this page do not expire. They stay private to you until you share or delete the page.<br>{esc(latest['speko_expiry'])}</div>
</header>
{schedule_block()}
{video_block(latest, 0)}
{channel_kit()}
<h2>Earlier videos</h2>
{''.join(f'<details class="prev"><summary>{esc(re.sub("<[^>]+>", "", v["headline"]))} · {esc(v["date"])}</summary><div class="muted" style="margin-bottom:16px">{esc(v["speko_expiry"])}</div>{video_block(v, i + 1)}</details>' for i, v in enumerate(earlier))}
</div>
<script>
let downloadsP = null;
function getDownloads() {{
  if (!downloadsP) downloadsP = (window.claude && window.claude.use) ? window.claude.use('downloads') : Promise.resolve(null);
  return downloadsP;
}}
async function save(path, name, btn, st) {{
  btn.disabled = true; st.textContent = 'Preparing…';
  try {{
    const dl = await getDownloads();
    if (!dl) {{ st.textContent = 'Downloads are not available in this view. Open the page on claude.ai in a browser.'; return; }}
    const res = await fetch(path);
    if (!res.ok) throw {{ message: 'File could not be loaded (' + res.status + ').' }};
    const blob = await res.blob();
    st.textContent = 'Confirm the save in the prompt.';
    await dl.save({{ filename: name, data: blob }});
    st.textContent = 'Saved.';
  }} catch (e) {{
    const c = e && e.code;
    st.textContent = c === 'declined' ? 'Save cancelled.' : c === 'rate_limited' ? 'Another save is in progress. Try again in a moment.'
      : c === 'host_unavailable' ? 'This app cannot save files. Open the page in a browser or on a computer.'
      : (e && e.message) ? e.message : 'Save failed. Try again.';
  }} finally {{ btn.disabled = false; }}
}}
for (const host of document.querySelectorAll('.js-sections')) {{
  const DATA = JSON.parse(host.dataset.files);
  for (const s of DATA) {{
    const sec = document.createElement('section');
    const h = document.createElement('h2');
    const n = document.createElement('span'); n.className = 'n'; n.textContent = s.num;
    h.append(n, document.createTextNode(s.title + (s.num === '4' || s.num === '5' ? ' (file)' : '')));
    const list = document.createElement('div'); list.className = 'files';
    for (const f of s.files) {{
      const row = document.createElement('div'); row.className = 'file';
      const info = document.createElement('div');
      const d = document.createElement('div'); d.className = 'desc'; d.textContent = f.desc;
      const nm = document.createElement('div'); nm.className = 'name'; nm.textContent = f.name;
      const ty = document.createElement('div'); ty.className = 'type'; ty.textContent = f.type + ' · ' + f.size + ' · link does not expire';
      const st = document.createElement('div'); st.className = 'status'; st.setAttribute('role', 'status');
      info.append(d, nm, ty, st);
      const b = document.createElement('button'); b.className = 'dl'; b.type = 'button'; b.textContent = 'Download';
      b.addEventListener('click', () => save(f.path, f.name, b, st));
      row.append(info, b); list.append(row);
    }}
    sec.append(h, list); host.append(sec);
  }}
}}
for (const b of document.querySelectorAll('.js-save')) {{
  b.addEventListener('click', () => save(b.dataset.path, b.dataset.name, b, b.nextElementSibling));
}}
for (const b of document.querySelectorAll('.js-copy')) {{
  b.addEventListener('click', async () => {{
    const pre = (b.closest('.field') || b.closest('section')).querySelector('pre');
    const st = b.parentElement.querySelector('.status');
    try {{ await navigator.clipboard.writeText(pre.textContent); st.textContent = 'Copied.'; }}
    catch {{ const r = document.createRange(); r.selectNodeContents(pre);
      const s = getSelection(); s.removeAllRanges(); s.addRange(r); st.textContent = 'Selected. Press Ctrl+C or Cmd+C to copy.'; }}
  }});
}}
</script>
'''
open(os.path.join(SITE, 'index.html'), 'w').write(body)
print('ok', len(body))
