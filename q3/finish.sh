#!/bin/sh
set -eu
python score.py
ffmpeg -v error -y -i master.mp4 -i score.wav -c:v copy -c:a aac -b:a 192k -movflags +faststart QFold-Off-at-Six.mp4
ffmpeg -v error -y -i master.mp4 -i score.wav -vf scale=720:1280:flags=lanczos -c:v libx264 -threads 2 -profile:v baseline -level 3.1 -pix_fmt yuv420p -crf 18 -maxrate 2700k -bufsize 4000k -preset veryfast -c:a aac -ar 44100 -b:a 128k -movflags +faststart QFold-Off-at-Six-Android.mp4
for file in QFold*.mp4; do
 ffprobe -v error -show_entries stream=codec_name,profile,width,height,r_frame_rate,duration,nb_frames -of compact "$file"
 ffmpeg -hide_banner -xerror -i "$file" -af ebur128=peak=true -f null - 2>&1 | tail -14
 md5sum "$file"
done
