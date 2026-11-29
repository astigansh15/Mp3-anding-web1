#!/bin/bash
# usage: build_final.sh <dir> <prefix> <duration>
# Builds <prefix>_FINAL.mp4 (with narration) and <prefix>_silent_combined.mp4.
# If <prefix>_thumbnail_vertical_1080x1920.jpg exists, the FINAL video
#   1) opens with the thumbnail as a 0.3 s cover frame (so it can be picked as the cover in TikTok/YouTube/Facebook)
#   2) carries the thumbnail embedded as MP4 cover art.
set -e
d=$1; P=$2; T=$3
CF=0.3
cd /home/user/gangstashorts/$d
ls slides/*.mp4 | sort | sed "s/^/file '/;s/$/'/" > concat.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i concat.txt -c copy silent_tmp.mp4
ffmpeg -y -loglevel error -i silent_tmp.mp4 -c:v libx264 -preset slow -crf 25 -maxrate 1900k -bufsize 3800k -pix_fmt yuv420p -movflags +faststart ${P}_silent_combined.mp4
THUMB=${P}_thumbnail_vertical_1080x1920.jpg
if [ -f "$THUMB" ]; then
  ffmpeg -y -loglevel error -loop 1 -framerate 30 -t $CF -i "$THUMB" -vf "scale=1080:1920,format=yuv420p" -c:v libx264 -preset slow -crf 18 -r 30 cover_tmp.mp4
  printf "file 'cover_tmp.mp4'\nfile 'silent_tmp.mp4'\n" > concat2.txt
  ffmpeg -y -loglevel error -f concat -safe 0 -i concat2.txt -c copy video_tmp.mp4
  if [ "${WM:-1}" = "1" ]; then
    # animated logo (top-left, inside the border) + 'gangstashorts' text (bottom-right, under subtitles); not on the cover frame
    K=/home/user/gangstashorts/channel-kit/wm
    ffmpeg -y -loglevel error -i video_tmp.mp4 -stream_loop -1 -i $K/wm_logo.mov -stream_loop -1 -i $K/wm_text.mov \
      -filter_complex "[0:v][1:v]overlay=162:158:enable='gte(t,$CF)':shortest=1[a];[a][2:v]overlay=618:1478:enable='gte(t,$CF)':shortest=1,format=yuv420p" \
      -c:v libx264 -preset slow -crf 18 -r 30 video_wm.mp4 && mv video_wm.mp4 video_tmp.mp4
  fi
  TT=$(python3 -c "print($T + $CF)")
  ffmpeg -y -loglevel error -i video_tmp.mp4 -i ${AUDIO:-narration.wav} -map 0:v -map 1:a -c:v libx264 -preset slow -crf 25 -maxrate 1900k -bufsize 3800k -pix_fmt yuv420p -c:a aac -b:a 256k -af "adelay=300|300,apad" -t $TT -movflags +faststart ${P}_FINAL.mp4
  python3 -c "from PIL import Image; Image.open('$THUMB').save('/tmp/_cover.jpg', quality=85)"
  ffmpeg -y -loglevel error -i ${P}_FINAL.mp4 -i /tmp/_cover.jpg -map 0 -map 1 -c copy -disposition:v:1 attached_pic -movflags +faststart /tmp/_fc.mp4 && mv /tmp/_fc.mp4 ${P}_FINAL.mp4
  rm -f cover_tmp.mp4 video_tmp.mp4 concat2.txt
else
  ffmpeg -y -loglevel error -i silent_tmp.mp4 -i ${AUDIO:-narration.wav} -map 0:v -map 1:a -c:v libx264 -preset slow -crf 25 -maxrate 1900k -bufsize 3800k -pix_fmt yuv420p -c:a aac -b:a 256k -af apad -t $T -movflags +faststart ${P}_FINAL.mp4
fi
rm silent_tmp.mp4
ffmpeg -y -loglevel error -ss 3 -i ${P}_FINAL.mp4 -map 0:v:0 -frames:v 1 -vf scale=540:960 -q:v 4 ${P}_poster.jpg
