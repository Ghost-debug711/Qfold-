from pathlib import Path as P
s=P('../extended/music.py').read_text().replace('L=27 if SHORT','L=30 if SHORT').replace('prog[:9]+[Bb,Eb,Eb]','prog[:10]+[Bb,Eb,Eb]').replace('([8,10,11] if SHORT','([8,10,11,12] if SHORT').replace('b>=10 if SHORT','b>=11 if SHORT')
s=s.replace('for a,p,f in [(.57','''def cue(a):
 if SHORT or a<13.5:return a
 if a<=18:return 13.5+(a-13.5)*.8
 if a<=22.62:return 17.1+(a-18)*3.6/4.62
 if a<28.38:return 20.7+(a-22.62)*3.9/5.76
 return a
for a,p,f in [(.57''')
s=s.replace(']:tap(a,p,f)',']:tap(cue(a),p,f)').replace(']:wash(a,d,v,p)',']:wash(cue(a),d if SHORT or a<13.5 else d*.8,v,p)').replace('tick(14.56+2.26*u,','tick(cue(14.56+2.26*u),').replace('glint(14.7+.36*j,','glint(cue(14.7+.36*j),').replace('glint(21.69+j*.105,','glint(cue(21.69)+j*.105,')
s=s.replace('18.36,22.44,25.13,28.19,35.34','17.32,20.48,22.38,28.45,35.34')
s=s.replace('ending=23.48;delivered=21.39','ending=26.48;delivered=24.39').replace('wash(20.4,.89','wash(23.4,.89')
s=s.replace('for j in range(2):\n a=delivered', '''# One sound per in-app companion. The same motif returns in its alert.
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
 a=delivered''')
s=s.replace('for a in ([14.55,delivered,ending] if SHORT else [14.55,delivered,40.24,47.35,ending]):','for a in ([14.55,delivered,ending] if SHORT else [14.33,delivered,40.24,47.35,ending]):').replace('dry=(bed+rhythm)*duck[:,None]','duck-=.18*np.exp(-((t-start-1.55)/1.2)**2)\ndry=(bed+rhythm)*duck[:,None]')
P('music.py').write_text(s)
