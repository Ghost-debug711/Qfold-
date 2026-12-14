#!/bin/bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1
make_audio(){
 python music.py short
 python music.py
}
finish(){
 local source=master$1.mp4 audio=$2 out="QFold-Crew-$1"
 ffmpeg -y -loglevel error -i "$source" -i "$audio" -c:v copy -c:a aac -b:a 224k -ar 48000 -movflags +faststart "$out.mp4"
 ffmpeg -y -loglevel error -i "$out.mp4" -vf scale=720:1280:flags=lanczos -threads 2 -c:v libx264 -profile:v baseline -level 3.1 -pix_fmt yuv420p -crf 18 -maxrate 2800k -bufsize 4000k -preset veryfast -c:a copy -movflags +faststart "$out-Android.mp4"
 for file in "$out.mp4" "$out-Android.mp4"; do
  ffprobe -v error -show_entries stream=codec_name,profile,width,height,r_frame_rate,duration,nb_frames -of compact "$file"
  ffmpeg -hide_banner -xerror -i "$file" -af ebur128=peak=true -f null - 2>&1 |tail -14
  md5sum "$file"
 done
}
case "${1:-all}" in
 audio) make_audio;;
 short) finish 30 short.wav;;
 long) finish 60 track.wav;;
 all) make_audio; finish 30 short.wav; finish 60 track.wav;;
esac
