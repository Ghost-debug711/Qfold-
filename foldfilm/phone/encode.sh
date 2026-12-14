set -eu
for pair in 15s:short Vertical:vertical Widescreen:wide; do
 from=${pair%:*}
 to=${pair#*:}
 scale=540:960
 duration=24; if test "$to" = short; then duration=15; fi
 if test "$to" = wide; then scale=960:540; fi
 ffmpeg -hide_banner -loglevel error -y -threads 2 -i QFold-$from.mp4 -vf "scale=$scale:flags=lanczos,setsar=1,format=yuv420p" -c:v libx264 -profile:v baseline -level 3.1 -preset veryfast -threads 2 -r 30 -g 30 -bf 0 -tag:v avc1 -crf 20 -maxrate 1175k -bufsize 1650k -ar 44100 -ac 2 -c:a aac -profile:a aac_low -b:a 112k -af "volume=-1.5dB,atrim=end=$duration" -movflags +faststart -map_metadata -1 phone/QFold-$to.mp4
done
ffmpeg -hide_banner -loglevel error -y -threads 2 -i QFold-15s.mp4 -filter_complex "[0:v]fps=10,scale=288:512:flags=lanczos,split[a][b];[a]palettegen=max_colors=192[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" -loop 0 phone/QFold-preview.gif
ls -lh phone
