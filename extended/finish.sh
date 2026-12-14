#!/bin/sh
set -eu
export OPENBLAS_NUM_THREADS=1
python music.py
ffmpeg -v error -y -i master.mp4 -i track.wav -c:v copy -c:a aac -b:a 224k -movflags +faststart QFold-Creator-Day.mp4
ffmpeg -v error -y -i master.mp4 -i track.wav -vf scale=720:1280:flags=lanczos -c:v libx264 -threads 2 -profile:v baseline -level 3.1 -pix_fmt yuv420p -crf 18 -maxrate 2800k -bufsize 4000k -preset veryfast -c:a aac -ar 48000 -b:a 224k -movflags +faststart QFold-Creator-Day-Android.mp4
if [ -f "${SHORT_FILM:-original.mp4}" ]; then
 python music.py short
 ffmpeg -v error -y -i "${SHORT_FILM:-original.mp4}" -i short.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 224k -movflags +faststart QFold-Off-at-Six-Remix.mp4
fi
for file in QFold*.mp4; do
 ffprobe -v error -show_entries stream=codec_name,profile,width,height,r_frame_rate,duration,nb_frames -of compact "$file"
 ffmpeg -hide_banner -xerror -i "$file" -af ebur128=peak=true -f null - 2>&1 | tail -14
 md5sum "$file"
done
