set -e
ffmpeg -hide_banner -loglevel error -y -loop 1 -framerate 30 -t 2 -i ../crew/stills/2.png -loop 1 -framerate 30 -t 5 -i ../crew/stills/1.png -loop 1 -framerate 30 -t 2 -i ../crew/stills/0.png -i ../crew/track.wav -filter_complex "
[0:v]scale=720:1280,setsar=1,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='Coconut iced latte':x=(w-tw)/2:y=870:fontsize=53:fontcolor=white:box=1:boxcolor=0x301408@0.88:boxborderw=20[a];
[1:v]split=2[x][y];
[x]trim=duration=2.5,crop=626:626:626:0,scale=1280:1280,crop=720:1280,setsar=1,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='01   Freeze black coffee':x=(w-tw)/2:y=870:fontsize=43:fontcolor=white:box=1:boxcolor=0x301408@0.88:boxborderw=20[b];
[y]trim=duration=2.5,crop=626:626:0:0,scale=1280:1280,crop=720:1280,setsar=1,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='02   Add coconut milk':x=(w-tw)/2:y=870:fontsize=44:fontcolor=white:box=1:boxcolor=0x301408@0.88:boxborderw=20[c];
[2:v]scale=1280:1280,crop=720:1280:288:0,setsar=1,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='No more watery coffee.':x=(w-tw)/2:y=870:fontsize=43:fontcolor=white:box=1:boxcolor=0x301408@0.88:boxborderw=20[d];
[a][b][c][d]concat=n=4:v=1:a=0,format=yuv420p[v];
[3:a]atrim=duration=9,afade=t=out:st=8.2:d=0.8,volume=0.65[s]" -map '[v]' -map '[s]' -c:v libx264 -threads 3 -crf 20 -preset fast -c:a aac -b:a 128k -movflags +faststart static/latte.mp4
