"""Off at Six • 120 BPM, D major, dry clicks / pitch-bent glass / plucked bass."""
import numpy as np
from scipy.signal import sosfilt, butter
from scipy.io.wavfile import write
R=48000
rng=np.random.default_rng(305)
mix=np.zeros((27*R,2))
pi=np.pi
s=lambda x:np.sin(2*pi*x)
freq=lambda n:440*2**((n-69)/12)
time=lambda d:np.arange(int(R*d))/R
def add(at,y,v,pan=0):
 i=int(at*R);n=min(len(mix)-i,len(y))
 if n<=0:return
 mix[i:i+n]+=v*y[:n,None]*np.sqrt([1-pan,1+pan])
def noise(t,lo,hi):
 y=sosfilt(butter(2,[lo,hi],'bandpass',fs=R,output='sos'),rng.normal(size=len(t)))
 return y/np.std(y)
def note(at,n,d,v,pan=0,sharp=.47):
 t=time(6*d);u=freq(n)*t
 ph=u+.033*s(u*2.003)*np.exp(-t/.1)
 y=s(ph)+sharp*np.exp(-t/(d*.51))*(s(2.001*u)+.42*s(3.004*u)+.15*s(5*u))
 y*=np.exp(-t/d)*(1-np.exp(-t/.002))
 add(at,y,v,pan);add(at+.188,y,v*.14,-pan);add(at+.375,y,v*.06,pan)
def thump(at,v):
 t=time(.47);y=s(53*t+2.01*(1-np.exp(-t*64)))
 add(at,(y+.19*s(109*t))*np.exp(-t*13)+.1*noise(t,1200,5000)*np.exp(-240*t),v)
def click(at,v=.14,pan=0,n=1000):
 t=time(.098)
 add(at,((.7*s(t*n)+.38*s(1.69*t*n))*np.exp(-147*t)+.47*noise(t,1600,8800)*np.exp(-235*t)),v,pan)
def pop(at,n,v,pan=0):
 t=time(.23);y=s(t*n+.0018*n*(1-np.exp(-t*185)))
 add(at,y*np.exp(-26*t),v,pan);click(at+.007,v*.36,pan,n*3)
def sweep(at,d,v,sign=1):
 t=time(d);f=t/d
 y=(noise(t,170,950)+.35*noise(t,1300,6500))*np.sin(f*pi)**2.7
 for a in [-1,1]:add(at,y*(.5+a*sign*(f-.5)),v,a*.83)
def clap(at,v):
 t=time(.22)
 for i in [0,.012,.021]:
  add(at+i,noise(t,980,3500)*np.exp(-t*(130 if i!=.021 else 26)),v,(-.3 if i else .3))
 add(at,s(218*t)*np.exp(-t*42),v*2)
# Cue sheet in seconds. Aspirated shutter, ice against glass, two-tap notification motif.
for a in (1.25,1.64,1.97):
 click(a,.24,-.23,1640)
 click(a+.052,.14,.26,810)
 t=time(.1)
 add(a,noise(t,750,5800)*np.exp(-t*63),.108)
for j in range(10):
 a=.06+rng.uniform(0,1.36)
 t=time(.48);u=t*rng.choice([988,1318,1976,2217,2489])
 add(a,(s(u)+.53*s(2.057*u)+.21*s(3.92*u))*np.exp(-t*18),.026,rng.uniform(-.48,.48))
# Rhodes-like chord beds with alternating offbeats. Drop bass during the scrub and the evening cut.
A=[38,57,61,66,76];B=[35,54,57,62,69];C=[31,54,59,62,69];D=[33,52,59,62,69]
for b,ch in enumerate([A,B,C,D,A,B,C,B,C,A,D,B,A]):
 b*=2
 for j,n in enumerate(ch[1:]):note(b+j*.016,n,.58,.075 if b!=14 else .047,(-1)**j*.44,.18)
 for ofs,iv,amp in [(0,0,.28),(.38,12,.135),(.75,0,.19),(1.375,7,.16),(1.75,12,.19)]:
  if b in [14,20,22,24] and ofs>0:continue
  if b==16 and ofs>1:continue
  note(b+ofs,ch[0]+iv,.167 if ofs else .265,amp,0,.55)
for a in [0,.75,1.375,2.5,3,3.75,4,4.75,5.375,6,6.5,7.25,8,8.75,9.375,10.25,11,11.75,12,12.75,13.5,14,16.875,18,18.5,19.25,20,21,23.5,24,24.75]:thump(a,.43)
for a in [.5,1.5,3.5,4.5,5.5,6.5,7.5,8.5,9.5,10.5,11.5,12.5,13.5,17.5,18.5,19.5,20.5,23.5,24.5]:clap(a,.071)
for a in np.arange(.25,24.75,.25):
 if 13.5<a<16.85 or 17.3<a<18.5 or 20.7<a<23.5:continue
 t=time(.16)
 add(a,noise(t,6500,11800)*np.exp(-t*(60 if a%.5 else 120)),.034 if a%.5 else .016,rng.uniform(-.55,.55))
for a,seq in [(0,[78,81,88]),(2.5,[74,78,85]),(6.5,[76,81,83]),(9,[78,81,88]),(12,[78,81,83]),(18.5,[78,81,88]),(24.12,[78,81,88])]:
 for j,n in enumerate(seq):note(a+[0,.188,.5][j],n,.14 if j<2 else (.445 if a>17 else .2),.139,[-.32,.32,0][j],.27)
for a,d,v,dr in [(0,.79,.053,1),(2.32,.82,.079,1),(5.12,.82,.075,-1),(6.08,.6,.081,1),(9.5,.6,.043,-1),(13.08,.91,.09,-1),(14.05,2.99,.033,1),(17.63,.79,.117,1),(18.69,.68,.063,-1),(20.53,.7,.053,1),(23.14,1.17,.09,1)]:sweep(a,d,v,dr)
for a,n,p in [(.57,510,-.31),(5,530,.28),(6,221,0),(7.25,659,.22),(10.25,880,.25),(13.5,330,.19),(14.56,440,-.55),(16.82,660,.55),(18,262,.21),(19.28,740,-.39),(19.58,987,.39),(24.65,523,0)]:pop(a,n,.28,p)
for a in [7.4,10.4]:
 for when in np.arange(a,a+1.31,.042):
  click(when+rng.uniform(0,.016),rng.uniform(.03,.08),rng.uniform(-.5,.2),rng.uniform(670,1700))
for p in np.linspace(.01,.99,31):
 f=0.5-np.sin(np.arcsin(1-2*p)/3)
 click(14.56+2.26*f,.117,p*1.4-.7,570+840*p)
for j,n in enumerate([62,66,69,73,76,81]):
 note(14.68+j*.362,n,.31,.103,(j-3)/4,.32)
for j,n in enumerate([74,81,86]):note(18.39+j*.1,n,.32,.122,.28*j-.27,.29)
for j,a in enumerate([21.39,21.86]):
 pop(a,510+170*j,.18,-.2+.4*j)
 note(a+.051,[78,81][j],.24,.127,.18-.3*j,.19)
 note(a+.162,[81,88][j],.32,.101,-.15+.3*j,.16)
for d,v in [(.091,.065),(.143,.058),(.317,.042)]:
 i=int(R*d);mix[i:]+=mix[:-i,::-1]*v
mix=np.tanh(mix*1.38)
mix*=np.clip((27-time(27))/.94,0,1)[:,None]
mix*=np.clip(time(27)/.05,0,1)[:,None]
write('score.wav',R,np.int16(mix*25100/abs(mix).max()))
