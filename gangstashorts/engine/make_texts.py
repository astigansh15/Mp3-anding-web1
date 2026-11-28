"""Write SRT + transcript notes for a project. usage: SCENES=mod python3 make_texts.py <dir> <prefix> "<TITLE>" "<hook style>" "<fix1;fix2;...>" "<edit note>"
"""
import sys, os, json, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import build_sub_lines
D, P, TITLE, HOOK, FIXES, EDIT = sys.argv[1:7]
S = importlib.import_module(os.environ['SCENES'])
W = json.load(open(os.path.join(D, 'words.json')))
L = build_sub_lines(W)


def ts(s):
    s += 0.3
    return f"{int(s // 3600):02d}:{int(s % 3600 // 60):02d}:{s % 60:06.3f}".replace('.', ',')


out = os.path.join(D, 'out')
os.makedirs(out, exist_ok=True)
open(os.path.join(out, f'{P}_subtitles_srt.txt'), 'w').write(
    '\n'.join(f"{i + 1}\n{ts(l['s'])} --> {ts(l['e'])}\n{' '.join(W[k]['w'] for k in l['idx'])}\n" for i, l in enumerate(L)))
n = [f"GANGSTASHORTS — {TITLE} — TRANSCRIPT NOTES", "",
     "Voice: Speko, Google TTS gemini-3.8-flash-lite-tts, voice 'Sulafat', soft New York tour-guide delivery",
     EDIT,
     "Music: original boom-bap instrumental (ElevenLabs Music), mixed to the gangstashorts audio standard (-14 LUFS, beat 15-19 dB under the voice).",
     "Transcription: Speko audio.transcribe with word timestamps, remapped onto the edited audio. SRT times include the 0.3 s cover frame.", "",
     "MISHEARINGS FIXED IN SUBTITLES:"] + ['  ' + f for f in FIXES.split(';') if f] + ["", f"HOOK STYLE (random this time): {HOOK}", "",
                                                                                     "SLIDE TIMING (seconds, before the cover frame):"]
for s in S.SLIDES:
    n.append(f"  {s['name']:<24}{s['start']:6.2f} – {s['end']:6.2f}   {s['title']}")
n += ["", "SUBTITLE LINES:"] + [f"  {l['s']:6.2f} → {l['e']:6.2f}  " + ' '.join(W[k]['w'] for k in l['idx']) for l in L]
open(os.path.join(out, f'{P}_transcript_notes.txt'), 'w').write('\n'.join(n) + '\n')
print('ok', len(L))
