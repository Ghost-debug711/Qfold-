import numpy as np, subprocess as sp,sys,re
from PIL import Image,ImageDraw,ImageFont
from scipy.io.wavfile import write
from scipy.signal import butter,sosfilt
WORD='SG LABZ'
LINE='Built in the shadows, seen by the world.'
LOGO='' # optional transparent white PNG in assets/
W=270 if 'preview' in sys.argv else 1080
H=W*16//9
title=Image.new('L',(1080,1920))
draw=ImageDraw.Draw(title)
def line(s,y,size,weight,value):
 font=ImageFont.truetype('/usr/share/fonts/opentype/urw-base35/NimbusSans-'+weight+'.otf',size)
 draw.text((518,y),s,anchor='mm',font=font,fill=value)
if LOGO:
 logo=Image.open(LOGO).convert('RGBA')
 logo.thumbnail((190,190))
 title.paste(logo.getchannel('A'),(518-logo.width//2,645-logo.height//2))
line(WORD,852,163,'Bold',255)
line(LINE,991,43,'Regular',223)
open('title.raw','wb').write(title.resize((W,H),Image.Resampling.LANCZOS).tobytes())
times={k:float(v) for k,v in re.findall(r'(\w+)=([.\d]+)',open('design.h').read())}
R=48000
t=np.arange(20*R)/R
rng=np.random.default_rng(42)
def air(freq):
 a=sosfilt(butter(2,freq,fs=R,output='sos'),rng.normal(size=len(t)))
 return a/a.std()
def sine(x):return np.sin(2*np.pi*x)
def swell(p,d):return np.exp(-((t-p)/d)**2)
sound=(.038*sine(55*t)+.024*sine(82.41*t)+.011*air(370))*(.37+swell(4,1.8)+swell(14.7,1.5))
for p,d in [(.37,.28),(3.85,1.17),(7,.65),(9,.49),(14.72,.72)]:
 sound+=swell(p,d)*(.028*air(1050)+.053*sine(110*t+1.3*sine(.24*t)))
for name,g in [('click',.8),('seat',.62),('impact',1)]:
 x=np.maximum(0,t-times[name])
 def hit(d):return np.exp(-x/d)*(x>0)
 sound+=g*(hit(.006)*(.23*air(9900)+.21*sine(2730*x))+.19*hit(.026)*sine(912*x)+.075*hit(.21)*sine(1320*x)+.51*hit(.47 if name=='impact' else .17)*sine(55*x+2.7*(1-hit(.024)))+.15*hit(.094)*air(320))
 if name=='impact':
  sound+=sum(.066*hit(1.24)*sine(hz*x) for hz in (220,330,440,554.37))
sound*=np.clip(t*50,0,1)*np.clip((20-t)*2,0,1)
stereo=np.stack([sound+.095*np.roll(sound,n) for n in (3217,4267)],1)
stereo=np.tanh(stereo*3.4)
write('score.wav',R,(stereo/abs(stereo).max()*23800).astype('int16'))
if "audio" in sys.argv: sys.exit()
sp.run('g++ -O3 -ffast-math -std=c++17 scene.cpp -o scene'.split(),check=True)
p=sp.Popen(['./scene',str(W)],stdout=sp.PIPE)
sp.run(f'ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i score.wav -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart'.split()+['preview.mp4' if W==270 else 'SG-LABZ.mp4'],stdin=p.stdout,check=True)
assert p.wait()==0
