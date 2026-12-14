"""One Drop • 120 BPM, D major, dry clicks / pitch-bent glass / plucked bass."""
import numpy as np
from scipy.signal import sosfilt, butter
from scipy.io.wavfile import write
R=48000
rng=np.random.default_rng(305)
mix=np.zeros((18*R,2))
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
# Warm keys, syncopated bass. Leave the time scrub open.
for b,ch in [(0,[38,57,61,66,76]),(2,[35,54,57,62,69]),(4,[31,54,59,62,69]),(6,[33,52,59,62,69]),(8,[35,54,57,62,69]),(10,[31,54,57,62,69]),(12,[38,57,61,66,76]),(14,[33,52,57,62,71]),(16,[38,57,62,66,76])]:
 for j,n in enumerate(ch[1:]):
  note(b+j*.016,n,.58,.071 if b!=8 else .045,(-1)**j*.44,.18)
 for ofs,iv,amp in [(0,0,.29),(.38,12,.145),(.75,0,.2),(1.375,7,.15),(1.75,12,.19)]:
  if b in [8,16] and ofs>0:continue
  if b==10 and ofs>1:continue
  note(b+ofs,ch[0]+iv,.167 if ofs else .265,amp,0,.55)
for a in [0,.75,1.375,2.5,3,3.75,4,4.75,5.375,6,6.75,7,8,10.5,11.5,12,12.75,13.375,14,14.75,15.5,16]:thump(a,.43)
for a in [.5,1.5,3.5,4.5,5.5,6.5,7.5,10.5,12.5,13.5,14.5]:clap(a,.076)
for a in np.arange(.25,15,.25):
 if 7.5<a<10.45 or 11<=a<12:continue
 t=time(.16)
 add(a,noise(t,6500,11800)*np.exp(-t*(60 if a%.5 else 120)),.034 if a%.5 else .016,rng.uniform(-.55,.55))
for a,seq in [(0,[78,81,88]),(3,[74,78,85]),(6,[76,81,83]),(12,[78,81,88]),(15.5,[78,81,88])]:
 for j,n in enumerate(seq):note(a+[0,.188,.5][j],n,.14 if j<2 else (.39 if a>11 else .2),.142,[-.32,.32,0][j],.27)
for a,d,v,dr in [(0,.84,.095,1),(1.62,.82,.085,-1),(2.54,.6,.093,1),(4.7,.56,.048,-1),(6.58,.91,.09,-1),(7.55,2.99,.033,1),(11.13,.79,.128,1),(12.19,.68,.065,-1),(14.5,1.44,.11,1)]:sweep(a,d,v,dr)
for a,n,p in [(1.5,530,.28),(2.5,221,0),(3.75,659,.22),(5.25,880,.25),(7,330,.19),(8.06,440,-.55),(10.32,660,.55),(11.5,262,.21),(12.78,740,-.39),(13.08,987,.39),(16,523,0)]:pop(a,n,.29,p)
for a in [3.88,5.38]:
 for when in np.arange(a,a+.86,.045):
  click(when+rng.uniform(0,.016),rng.uniform(.03,.08),rng.uniform(-.5,.2),rng.uniform(670,1700))
for p in np.linspace(.01,.99,31):
 f=0.5-np.sin(np.arcsin(1-2*p)/3)
 click(8.06+2.26*f,.117,p*1.4-.7,570+840*p)
for j,n in enumerate([62,66,69,73,76,81]):
 note(8.18+j*.362,n,.31,.103,(j-3)/4,.32)
for j,n in enumerate([74,81,86]):note(11.89+j*.1,n,.32,.135,.28*j-.27,.29)
# Stereo reflections, soft limiter and tail fade
for d,v in [(.091,.065),(.143,.058),(.317,.042)]:
 i=int(R*d);mix[i:]+=mix[:-i,::-1]*v
mix=np.tanh(mix*1.32)
mix*=np.clip((18-time(18))/.58,0,1)[:,None]
mix*=np.clip(time(18)/.05,0,1)[:,None]
write('score.wav',R,np.int16(mix*25600/abs(mix).max()))
