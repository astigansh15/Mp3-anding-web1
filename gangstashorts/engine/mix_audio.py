"""Mix narration + background beat to the gangstashorts audio standard.
usage: python3 mix_audio.py <project_dir> <beat.wav> <duration_s> [bed_lufs=-24] [duck_db=8]

Standard (short-form vertical video: TikTok / Reels / Shorts all normalize to about -14 LUFS):
  - voice: 80 Hz high-pass, gentle 2.5:1 compression, presence lift; dialog is the loudest element
  - beat:  40 Hz high-pass, -3 dB scoop at 2-4 kHz (where speech intelligibility lives),
           bed level -24 LUFS (~10 LU under the voice) when nobody is talking,
           ducked ~8 dB more while the narrator speaks (~18 LU under the voice), 0.6 s fade in, 2.2 s fade out
  - master: two-pass loudnorm to -14 LUFS integrated, true peak -1.5 dBTP (about -1 after)
Writes narration_music.wav and prints the measured levels.
"""
import sys, json, subprocess, os

D, BEAT, DUR = sys.argv[1], sys.argv[2], float(sys.argv[3])
BED = float(sys.argv[4]) if len(sys.argv) > 4 else -24.0
DUCK = float(sys.argv[5]) if len(sys.argv) > 5 else 8.0
os.chdir(D)


def lufs(f, extra=None):
    cmd = ['ffmpeg', '-hide_banner', '-nostats', '-i', f]
    if extra:
        cmd += ['-af', extra + ',ebur128=peak=true']
    else:
        cmd += ['-af', 'ebur128=peak=true']
    cmd += ['-f', 'null', '-']
    err = subprocess.run(cmd, capture_output=True, text=True).stderr
    summ = err[err.rfind('Summary:'):]
    i = float(summ.split('I:')[1].split('LUFS')[0])
    pk = float(summ.split('Peak:')[1].split('dBFS')[0]) if 'Peak:' in summ else None
    return i, pk


beat_i, _ = lufs(BEAT, f'atrim=0:{DUR}')
g_bed = BED - beat_i
# ratio chosen so loud speech pulls the bed down by about DUCK dB
fo = DUR - 2.2
voice = 'highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=1.5,equalizer=f=3500:width_type=o:width=1.2:g=2'
music = (f'atrim=0:{DUR},asetpts=PTS-STARTPTS,highpass=f=40,equalizer=f=3000:width_type=o:width=1.5:g=-3,'
         f'volume={g_bed:.2f}dB,afade=t=in:st=0:d=0.6,afade=t=out:st={fo:.2f}:d=2.2')
duck = f'sidechaincompress=threshold=0.04:ratio={1 + DUCK / 4:.2f}:attack=25:release=450:knee=4'
graph = (f'[0:a]aformat=channel_layouts=stereo:sample_rates=48000,{voice},asplit=3[v][sc][sc2];'
         f'[1:a]aformat=channel_layouts=stereo:sample_rates=48000,{music},asplit=2[m][m2];'
         f'[m][sc]{duck}[md];[m2][sc2]{duck}[mdo];'
         f'[v][md]amix=inputs=2:duration=longest:normalize=0,apad,atrim=0:{DUR}[mix]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'narration.wav', '-i', BEAT, '-filter_complex', graph,
                '-map', '[mix]', '-ar', '48000', '_premix.wav', '-map', '[mdo]', '-ar', '48000', '_bed.wav'], check=True)
# two-pass loudnorm on the whole mix
p1 = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', '_premix.wav', '-af',
                     'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
m = json.loads(p1[p1.rfind('{'):p1.rfind('}') + 1])
ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
      f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '_premix.wav', '-af', ln + ',aresample=48000', '-ar', '48000',
                'narration_music.wav'], check=True)
gain = -14 - float(m['input_i'])
vi, _ = lufs('narration.wav', voice)
bi, _ = lufs('_bed.wav')
fi, fpk = lufs('narration_music.wav')
print(f'voice {vi + gain:.1f} LUFS | beat bed overall {bi + gain:.1f} LUFS ({bi - vi:.1f} LU under voice) | '
      f'final {fi:.1f} LUFS, peak {fpk:.1f} dBFS')
if os.environ.get('KEEP'):
    sys.exit(0)
for f in ('_premix.wav', '_bed.wav'):
    os.remove(f)
