set -e
python build.py
ffmpeg -loglevel error -y -i SG-LABZ.mp4 -vf scale=720:1280:flags=lanczos -preset veryfast -crf 20 -c:v libx264 -c:a copy -movflags +faststart review.mp4
ffmpeg -loglevel error -y -ss 15.7 -i SG-LABZ.mp4 -frames:v 1 cover.png
bash sheet.sh SG-LABZ.mp4
