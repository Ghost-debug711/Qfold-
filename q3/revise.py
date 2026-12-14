from pathlib import Path as P
p=P('art.js');s=p.read_text().replace('One drop','Off at six',1)
def sub(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
sub('c.drawImage(images[key]||images[id],-w/2,-w/2,w,w);pop()', 'picture(id,-w/2,-w/2,w);pop()')
sub("['Orbit','Ripple','Loop']", "['Latte selfie','Espresso pour','Coconut latte']")
sub("brand(X,182,.68);headline('One drop.',495,192,out(t,.35,1.13))","brand(X,167,.75);headline('Schedule your',382,129,out(t,.15,.84));headline('social posts.',520,129,out(t,.25,.98))")
sub("let key=t<1.5&&!playingDemo?'r'+floor(30*t):choice","let key=choice")
sub('951-80*grab+377','965-80*grab+363')
sub('1444-196*drop','1470-222*drop')
sub('i?1210:745','i?1198:714')
sub('432,p),h=lerp(300,184','447,p),h=lerp(300,203')
sub('lerp(610,290','lerp(610,282')
sub('art(choice,-p*250','art(choice,-p*276')
sub('network(i,-22,-84,74)','network(i,-60,-118,72)')
sub('text(nameOf(i),36,-66,49','text(nameOf(i),-2,-100,50')
sub('347,-84','365,-118')
a=s.index(" let copy=i?");b=s.index(' pop();pop()',a)
s=s[:a]+''' let copy=i?['Lagos, would you','pay ₦6,000 for','this iced latte?']:['2 espresso shots.','1 cup coconut milk.','Pour over ice.']
 if(playingDemo&&alt[i])copy=i?['Which goes in first,','the ice or the','espresso?']:['My latte trick?','Freeze coffee into','ice cubes.']
 let type=prog(t,a+.078,a+.73)*copy.join('').length
 if(t<a+.066)text('Add caption…',-94,55,44,'#85848a',460,-.04,'left')
 for(let l=0;l<copy.length;l++){
  let line=copy[l],n=max(0,floor(type)),y=-5+l*65
  let ww=text(line.slice(0,n),-94,y,52,ink,540,-.046,'left')
  if(t>a+.066&&type>=0&&type<line.length)box(-89+ww,y-42,5,51,orange,2)
  type-=line.length
 }
''' +s[b:]
sub("let scale=1+sm(t,3.66,4.11)*.114-sm(t,5.94,6.55)*.114","let scale=1+sm(t,3.66,4.11)*.051-sm(t,5.94,6.55)*.051")
sub("headline('Two voices.',419,169,out(t,3.07,3.6))","headline('One photo.',286,134,out(t,3.03,3.48));headline('Two captions.',420,134,out(t,3.12,3.57))")
sub("895+offset-130*sin(shift*PI)","914+offset-93*sin(shift*PI)")
sub("667+465*shift","600+484*shift")
sub("text('Make time to create.',X,1154+112*(1-tag),68,ink,510,-.045)","text('Your social media scheduler.',X,1154+112*(1-tag),64,ink,540,-.047)")
sub("function render(t){","function workflow(t){")
p.write_text(s)
p=P('play.html');s=p.read_text().replace("artwork","photo").replace('QFold demo','QFold demo').replace('y>535&&y<1410','y>502&&y<1410').replace('y<980','y<958').replace('hover?1210:745','hover?1198:714').replace('box(94,y-201,892,402','box(75,y-219,930,438').replace("Drag the sun to set a time","Drag the dial to set a time")
p.write_text(s)
p=P('make.py');s=p.read_text().replace("image/jpeg;base64","image/png;base64").replace("*.jpg","*.png").replace('One drop','Off at six',1).replace('/tmp/qs','/tmp/creview').replace('One-Drop','Off-at-Six').replace('frame(1.4','frame(4.65').replace('18*fps','27*fps')
s=s[:s.index('enumerate([')]+'enumerate([0,.48,1.1,1.66,2.15,2.55,2.93,3.4,4.7,5.73,6.55,7.34,8.53,9.52,10.56,11.85,13.04,13.72,14.79,16,17.44,18.13,19.95,20.86,21.37,22.55,23.6,24.51,25.79,26.9]):'+s[s.index('\n    P(\'/tmp/creview/%'):]
p.write_text(s)
p=P('finish.sh');p.write_text(p.read_text().replace('One-Drop','Off-at-Six').replace('QFold-Android','QFold-Off-at-Six-Android'))
