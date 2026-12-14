"""Kitchen Hours • QFold. A 100 bpm original instrumental and tactile sound design."""
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfilt, oaconvolve
from scipy.ndimage import maximum_filter1d
from scipy.io.wavfile import write
import sys
R=48000
SHORT='short' in sys.argv
L=30 if SHORT else 60
N=R*L
rng=np.random.default_rng(1629)
U=rng.uniform
T=np.pi*2
def sine(cycles):return np.sin(T*cycles)
def sec(d):return np.arange(round(R*d))/R
def hz(n):return 440*2**((n-69)/12)
def stereo():return np.zeros((N,2))
keys,pluck,drums,bass,fx,air=[stereo() for i in range(6)]
def filt(y,f,typ='lowpass',order=2):
 return sosfilt(butter(order,f,fs=R,btype=typ,output='sos'),y,axis=0)
def noise(t,lo,hi):
 a=filt(rng.standard_normal(len(t)),[lo,hi],'bandpass')
 return a/(a.std()+1e-8)
def add(track,a,y,gain,pan=0):
 i=round(a*R);l=min(N-i,len(y))
 if l<1 or i<0:return
 track[i:i+l]+=y[:l,None]*np.sqrt([1-pan,1+pan])*gain
def env(t,att,rel):return (1-np.exp(-t/att))*np.exp(-t/rel)
def gate(t,d,release):return np.exp(-np.maximum(0,t-d)/release)
def tine(a,n,d,v,p):
 t=sec(d+.68);freq=hz(n)
 u=freq*t+.004*sine(t*4.2)
 tone=sine(u+.093*np.exp(-t/.132)*sine(u*2.002))+.32*sine(u*1.003)+.13*sine(u*2.01)*np.exp(-t/.39)
 tone+=.06*sine(5.006*u)*np.exp(-t/.102)
 add(keys,a,tone*env(t,.009,1.25)*gate(t,d,.125),v,p)
def string(a,n,d,v,p,mute=False):
 # Two slightly inharmonic strings. Pick position removes a band of harmonics.
 t=sec(d+.28);f=hz(n);tone=0
 bend=.008*f*.023*(1-np.exp(-t/.023))+.0016*f/5.3*sine(5.3*t)*np.minimum(1,t/.16)
 pick=U(.14,.21)
 for h in range(1,13):
  if h*f>8800:break
  amp=np.sin(np.pi*h*pick)*np.sin(np.pi*h*.29)/h**1.39
  u=h*f*(1+.000022*h*h)*t+h*bend
  tone+=amp*(sine(u)+.35*sine(u*.997+.08))*np.exp(-t*(1.81+h*.87 if not mute else 18+h*2.1))
 tone+=.026*noise(t,1100,6100)*np.exp(-t*91)
 tone*=gate(t,d,.041)*(1-np.exp(-t/.002))
 add(pluck,a,tone,v,p)
def sub(a,n,d,v,slide=0):
 t=sec(d+.24);f=hz(n)
 u=f*t+(.032*hz(n+slide)-.032*f)*(1-np.exp(-t/.032))+.092*(1-np.exp(-t*108))
 y=np.tanh(1.25*(sine(u)+.32*sine(2*u+.064)+.18*sine(3*u)*np.exp(-t*5)+.065*sine(5*u)))
 add(bass,a,y*env(t,.004,1.3)*gate(t,d,.039),v)
def kick(a,v):
 t=sec(.41);u=51*t+1.88*(1-np.exp(-t*62))+.39*(1-np.exp(-t*383))
 y=np.tanh(1.73*sine(u))*env(t,.00099,.086)+.12*noise(t,750,4700)*np.exp(-t*267)
 add(drums,a,y,v)
def shaker(a,v,p,kind):
 t=sec(.17)
 z=noise(t,4800 if kind else 6800,12800)
 y=z*env(t,.007 if kind else .001,.023 if kind else .011)
 add(drums,a,y,v,p)
def wood(a,v,p,drum=425):
 t=sec(.19)
 y=(sine(t*drum)+.41*sine(t*drum*1.825)+.19*sine(t*drum*3.42))*env(t,.0004,.021)
 y+=.61*noise(t,1120,4900)*np.exp(-t*141)
 add(drums,a,y,v,p)
def clap(a,v):
 t=sec(.22)
 for i in range(3):
  y=noise(t,980,6300)*env(t,.00045,.028 if i==2 else .0062)
  add(drums,a+i*.0093,y,v*(.76 if i==2 else 1),.24*(i-1))
 add(drums,a,.78*sine(202*t)*np.exp(-t*32),v)
def conga(a,n,v,p):
 t=sec(.29);u=n*t+.55*(1-np.exp(-t*145))
 y=(sine(u)+.41*sine(u*1.49)+.28*sine(u*2.08))*env(t,.001,.058)+.24*noise(t,510,4600)*np.exp(-t*141)
 add(drums,a,y,v,p)
# Eb major, 16ths per bar, gently late offbeats
Ab=(32,[55,60,63,70]);Gm=(31,[53,58,62,65]);Cm=(36,[58,62,63,67]);Fm=(29,[56,60,63,67]);Bb=(34,[56,60,62,67]);Eb=(39,[55,58,62,65])
prog=[Ab,Gm,Cm,Cm,Ab,Gm,Fm,Bb,Ab,Gm,Cm,Cm,Fm,Gm,Ab,Eb,Ab,Gm,Cm,Bb,Ab,Gm,Fm,Bb,Eb]
mel=[
 [(0,72,3),(3,75,2),(6,79,4),(11,77,1),(13,75,3)],
 [(2,74,1),(4,70,2),(7,67,5),(14,70,2)],
 [(0,72,4),(6,67,2),(9,70,1),(11,72,1),(13,75,2)],
 [(1,79,2),(4,77,2),(7,75,2),(10,70,1),(12,72,3)],
 [(2,68,1),(3,72,1),(6,75,4),(12,72,2),(14,68,1)],
 [(0,67,4),(5,70,2),(8,74,2),(11,77,2),(14,74,1)],
 [(0,72,3),(4,68,2),(7,65,4),(13,67,2)],
 [(1,70,1),(3,72,2),(6,74,3),(10,70,1),(13,77,2)]]
if SHORT:prog=prog[:10]+[Bb,Eb,Eb]
for b,(root,ch) in enumerate(prog):
 start=b*2.4
 quiet=(b in ([8,10,11,12] if SHORT else [0,6,12,15,16,23,24]))
 final=(b>=11 if SHORT else b==24)
 def beat(i):
  return max(.0001,start+i*.15+(.015 if i%2 else 0)+U(-.006,.006))
 # electric piano, strummed attack, muted guitar answer
 for j,n in enumerate(ch):tine(start+.009*j,n,2.1 if quiet else .91,.052 if not quiet else .06,[-.33,.37,-.46,.48][j])
 if not quiet:
  for j,n in enumerate(ch[1:]):
   tine(beat(10)+.013*j,n,.33,.04,(j-1)*.42)
  for st in [2,5,9,14]:
   for j,n in enumerate(ch[1:]):
    string(beat(st)+j*.006,n+12,.076,.066,-.51,True)
 if b not in [6,12,15,23] and not final:
  motif=mel[b%8] if b not in [20,21] else mel[b-20]
  for j,(i,n,d) in enumerate(motif):
   a=beat(i)
   string(a,n,.15*d,U(.171,.205),.21)
   if j in [0,2]:tine(a+.01,n-12,.15*d,.036,-.32)
   if b in [8,9,10,20,21]:string(a+.017,n-12,.14*d,.102,-.41)
 else:
  for j,n in enumerate(ch[1:]):string(start+.15*j,n+12,.61,.153,.2-j*.2)
 if quiet:
  if b!=0:sub(start,root,.96,.173)
  if b in [6,12,23]:
   for j in range(6):shaker(beat(10+j),.032+j*.009,.45-j*.14,1)
  continue
 for i,d,s in [(0,.54,0),(6,.24,0),(9,.31,12),(12,.293,0),(15,.105,7)]:
  sub(beat(i)+.019,root+s,d,.224 if s==0 else .136,-3 if s else 0)
 for i in ([0,6,10,14] if b%2 else [0,5,8,12]):
  kick(beat(i),.482 if i==0 else .38)
 for i in range(16):
  shaker(beat(i),[.052,.056,.088,.038][i%4]*U(.77,1.13),.44 if i%2 else -.32,i%2)
 for i in [3,6,11,14]:wood(beat(i),.105 if i in [3,11] else .068,.35,420 if i in [3,11] else 610)
 for i in [4,12]:clap(beat(i)+.011,.092)
 for i,n in ([(2,183),(7,271),(10,184),(13,223),(15,295)] if b%2 else [(3,242),(7,151),(11,225),(14,172)]):
  conga(beat(i),n,U(.076,.128),-.31)
 if b%4==3:
  for j,n in enumerate([258,209,182]):conga(beat(13+j),n,.124,.23)
# Sound effects. Sparkling ice harmonics, wet pour, and moving air.
def tick(a,v=.075,p=.0,n=910):
 t=sec(.074);y=(.69*sine(t*n)+.4*sine(t*n*1.83))*np.exp(-t*121)+.52*noise(t,1300,8150)*np.exp(-t*201)
 add(fx,a,y,v,p)
def glint(a,n,v,p=0):
 t=sec(1.38);f=hz(n)
 y=(sine(t*f)+.22*sine(t*f*2.005)*np.exp(-t*7)+.08*sine(t*f*3.74)*np.exp(-t*19))
 add(fx,a,y*env(t,.0024,.19),v,p)
def tap(a,p=0,base=350):
 t=sec(.19);u=base*t+.79*(1-np.exp(-t*148))
 add(fx,a,(sine(u)+.22*sine(u*2.6))*env(t,.00066,.028),.226,p)
 tick(a+.014,.14,p,base*3.2)
def wash(a,d,v,pan):
 t=sec(d);u=t/d
 y=(.72*noise(t,120,720)+.27*noise(t,680,2300)+.12*noise(t,2400,7200))*np.sin(np.pi*u)**3
 add(air,a,y*(1-u),v,pan);add(air,a,y*u,v,-pan)
def typing(a,d):
 for t in np.arange(a,a+d,.061):tick(t+U(0,.023),U(.032,.079),U(-.38,.33),U(440,1370))
def pour(a,d):
 t=sec(d)
 add(air,a,(noise(t,170,1250)*.57+noise(t,2350,8400)*.15)*np.sin(np.pi*t/d)**1.6,.082,-.21)
 for j in range(round(105*d)):
  f=U(365,2200);q=sec(.033);v=U(.02,d-.03)
  add(fx,a+v,sine(q*f+q*q*f*4)*env(q,.00041,.0059),U(.018,.047)*np.sin(v/d*np.pi),U(-.44,.4))
for i in range(7):glint(U(.03,.45),rng.choice([89,94,99,103]),.025,U(-.66,.48))
pour(.7,1.49)
for a in [1.25,1.64,1.97]:
 tick(a,.18,-.26,1460);tick(a+.043,.16,.22,822)
 t=sec(.105);add(fx,a,noise(t,400,4400)*np.exp(-t*62),.116)
def cue(a):
 if SHORT or a<13.5:return a
 if a<=18:return 13.5+(a-13.5)*.8
 if a<=22.62:return 17.1+(a-18)*3.6/4.62
 if a<28.38:return 20.7+(a-22.62)*3.9/5.76
 return a
for a,p,f in [(.57,-.1,414),(5,.23,470),(6,0,260),(7.25,.25,408),(10.25,.28,545),(13.5,.14,329),(14.56,-.45,394),(16.82,.44,532),(18,.1,258)]:tap(cue(a),p,f)
for a,d,v,p in [(2.21,.94,.104,-.72),(5.1,1.05,.092,.83),(6.09,.78,.073,-.5),(9.26,.95,.041,-.72),(13.05,.94,.133,-.7),(14.2,3.1,.034,.8),(17.43,.88,.133,.71)]:wash(cue(a),d if SHORT or a<13.5 else d*.8,v,p)
for a in [7.4,10.4]:typing(a,1.28)
for r in np.linspace(.01,.99,29):
 u=.5-np.sin(np.arcsin(1-2*r)/3)
 tick(cue(14.56+2.26*u),.112,r*1.4-.7,490+918*r)
for j,n in enumerate([65,68,72,75,77,82]):glint(cue(14.7+.36*j),n,.054,(j-3)/5)
if not SHORT:
 for a,p,f in [(21.6,.23,386),(25.3,.29,368),(30.14,0,468),(32.79,-.15,411),(33.63,-.24,350),(40.3,-.19,420),(41.54,.3,289),(44.61,.17,380),(46.05,.19,480),(48.01,.25,528),(52.05,.25,349),(53.66,.25,456)]:tap(cue(a),p,f)
 for a in [17.32,20.48,22.38,28.45,35.34,39.14,46.74,49.37]:wash(a,.89,.094,.67)
 typing(30.7,1.8);typing(42,1.94);pour(47.16,1.93)
 for j,n in enumerate([72,75,79]):
  glint(cue(21.69)+j*.105,n,.096)
  glint(46.13+j*.097,n,.081)
 for a,n in [(30.24,77),(33.79,79),(40.45,75),(48.14,82),(52.16,79),(53.74,82)]:glint(a,n,.086)
 ending=55.64;delivered=36.28
else:
 ending=26.48;delivered=24.39
 for j,n in enumerate([72,75,79]):glint(18.32+j*.105,n,.11)
 wash(23.4,.89,.083,-.7)
# One sound per in-app companion. The same motif returns in its alert.
def voice(who,a,gain):
 if who==0:
  tap(a,-.19,465)
  glint(a+.049,75,.091*gain,-.17);glint(a+.137,82,.082*gain,.02)
 if who==1:
  t=sec(.4)
  y=sine(hz(70)*t+145*t*(1-np.exp(-28*t)))*env(t,.004,.063)
  add(fx,a,y,.128*gain,.17);glint(a+.075,79,.09*gain,.2)
 if who==2:
  for j,n in enumerate([70,75,79]):glint(a+.068*j,n,gain*(.111-j*.012),.2-j*.19)
start=19.95 if SHORT else 24.6
wash(start-.28,.76,.083,-.7)
for i in range(3):
 a=start+.86+.57*i
 tick(a,.114,.32,910)
 voice(i,a,1.05)
if not SHORT:
 voice(1,33.67,.61)
 voice(0,40.36,.72)
 voice(2,48.01,.53)
 voice(1,50.16,.91)
voice(2,delivered-.16,.61)
for j in range(2):
 a=delivered+j*.47;tap(a,j*.44-.22,396+j*128)
 glint(a+.06,75+j*4,.1,-.29);glint(a+.182,79+j*3,.098,.29)
wash(ending-.4,1.25,.143,.7)
kick(ending+.26,.42)
for j,n in enumerate([70,75,79,82]):
 a=ending+[.39,.54,.84,1.42][j]
 string(a,n-12,.6,.264,.15);glint(a,n,.122 if j==3 else .082,-.19)
tine(ending+1.42,63,1.3,.141,.14);sub(ending+1.42,39,.78,.184,-7)
# Stereo treatment. Warm tempo delay, short wood room and a longer reverb for melody.
def room(bus,decay,pre):
 t=sec(decay);out=stereo()
 for ch in [0,1]:
  ir=filt(rng.standard_normal(len(t)),[390,6400],'bandpass')*env(t,.015,decay/6.1)
  ir[:int(pre*R)]=0;ir/=np.linalg.norm(ir)
  out[:,ch]=oaconvolve(bus[:,ch],ir)[:N]
 return out
for i,g in [(1,.147),(2,.078)]:
 d=int(.45*R*i);pluck[d:]+=pluck[:-d,::-1]*g
keys=filt(keys,3100);pluck=filt(pluck,7500)
bed=keys+pluck+room(pluck+.6*keys,1.68,.025)*.21
effects=1.09*fx+air+room(fx,1.1,.016)*.125
rhythm=drums*.92+bass*.705+room(drums,.43,.008)*.109
def comp(x):
 return np.sqrt(np.mean(x*x))
print('raw rms keys, guitar, drums, bass, foley',*[round(comp(x),3) for x in [keys,pluck,drums,bass,fx]])
# Keep centered transients, allow space as the handoff notifications arrive.
t=sec(L)
duck=np.ones(N)
for a in ([14.55,delivered,ending] if SHORT else [14.33,delivered,40.24,47.35,ending]):
 duck-=.19*np.exp(-((t-a)/.63)**2)
duck-=.18*np.exp(-((t-start-1.55)/1.2)**2)
dry=(bed+rhythm)*duck[:,None]
mix=filt(dry+effects,32,'highpass')
mix+=.19*filt(mix,1700,'highpass')
# Mid/side width only above bass. Preserve the mono signal for small speakers.
side=filt(mix[:,0]-mix[:,1],210,'highpass')
mix+=side[:,None]*np.array([.24,-.24])
mix=np.tanh(mix*1.44)
peak=maximum_filter1d(abs(mix).max(axis=1),size=1201)
gain=np.minimum(1,.769/(peak+.00001))
gain=filt(gain-1,48,'lowpass')+1
mix*=gain[:,None]
mix*=np.clip((L-t)/1.06,0,1)[:,None]*np.clip(t/.03,0,1)[:,None]
mix*=min(.795/abs(mix).max(),1.08)
print('peak and rms',np.abs(mix).max(),comp(mix))
write('short.wav' if SHORT else 'track.wav',R,np.int16(mix*32767))
