// QFold • Off at six. All coordinates in portrait pixels. Clock in seconds.
const cv=document.querySelector("canvas"),c=cv.getContext("2d",{alpha:false}),W=1080,H=1920,X=540,Y=960
const {PI,abs,min,max,sin,cos,sqrt,pow,exp,floor,round}=Math,T=2*PI
const cl=n=>min(1,max(0,n)),lerp=(a,b,p)=>a+(b-a)*p,prog=(t,a,b)=>cl((t-a)/(b-a)),sm=(t,a,b)=>{let v=prog(t,a,b);return v*v*(3-2*v)},e=(t,a,b)=>{let u=prog(t,a,b);return u<.5?8*u**4:1-8*(1-u)**4},spring=(t,a,b)=>{let u=prog(t,a,b);return u==1?1:1-exp(-7*u)*cos(10*u)},out=(t,a,b)=>1-(1-prog(t,a,b))**4
const ink='#161519',orange='#ff6024',paper='#f5f4ef',milk='#fffefa',mint='#aff6cf'
const path=d=>new Path2D(d),arrow=path('M0 10Q-4 -13 16 -3L180 73Q199 85 174 95L111 111L163 179Q171 189 158 197L131 215Q121 221 113 210L66 135L22 186Q9 202 6 181Z')
function push(x=0,y=0,s=1,a=0,sy=s){c.save();c.translate(x,y);c.rotate(a);c.scale(s,sy)}
function pop(){c.restore()}
function alpha(v){c.globalAlpha*=cl(v)}
function tint(a,b,f){return 'rgb('+a.map((x,i)=>round(lerp(x,b[i],f))).join(',')+')'}
function ramp(x,y,X,Y,...colors){let g=c.createLinearGradient(x,y,X,Y);colors.forEach((v,i)=>g.addColorStop(i/(colors.length-1),v));return g}
function box(x,y,w,h,f,r=0,stroke=0){c.beginPath();c.roundRect(x,y,w,h,r);paint(f,stroke)}
function disc(x,y,r,f,stroke=0){c.beginPath();c.arc(x,y,r,0,T);paint(f,stroke)}
function paint(f,w){if(w){c.strokeStyle=f;c.lineWidth=w;c.stroke()}else{c.fillStyle=f;c.fill()}}
function clip(x,y,w,h,r){c.beginPath();c.roundRect(x,y,w,h,r);c.clip()}
function text(s,x,y,size,color=ink,wt=670,ls=-.055,align='center',font='D'){
 c.font=wt+' '+size+'px '+font;c.letterSpacing=(size*ls)+'px';c.fillStyle=color;c.textAlign=align;c.textBaseline='alphabetic';c.fillText(s,x,y);return c.measureText(s).width
}
function line(x,y,X,Y,f,w){c.beginPath();c.moveTo(x,y);c.lineTo(X,Y);paint(f,w)}
function shadow(y,b,f='#08051b30'){let k=cv.width/1080;c.shadowOffsetY=y*k;c.shadowColor=f;c.shadowBlur=b*k}
function clear(){shadow(0,0,'#0000')}
function sign(x,y,h,fold=1){
 push(x-h/2,y-h/2,h/32)
 c.fillStyle=orange;c.fill(path('M2 16 15 3h15L17 16Z'))
 push(0,16,1,0,fold);c.fillStyle=fold<0?'#ed4818':'#ffac72';c.fill(path('M2 -.1H17L30 13H15Z'));pop();pop()
}
function brand(x,y,k,col=ink,fold=1){
 push(x,y,k);sign(-159,0,114,fold);text('QFold',46,37,111,col,800,-.067,'center','M');pop()
}
function cursor(x,y,k,angle,press=0){
 if(k<=0)return
 push(x,y,k*(1-press*.23),angle);shadow(36-press*24,26,'#16090653')
 c.fillStyle='#923010';c.fill(arrow);clear()
 for(let i=15;i>=0;i-=3){push(0,i);c.fillStyle=i?ramp(0,0,165,110,'#aa2f00','#f65409','#ae2401','#8e2003'):ramp(10,0,85,192,'#ffb27e','#ff752a','#fc4d04','#ff702a');c.fill(arrow);pop()}
 c.strokeStyle=ramp(0,0,65,145,'#fff9d6','#ffab77','#ff7226');c.lineWidth=4;c.stroke(arrow);pop()
}
function ripple(t,x,y,a,col=orange){
 let p=prog(t,a,a+.43);if(p==0||p==1)return;push(x,y);alpha(1-p);disc(0,0,16+156*(1-(1-p)**2),col,12-10*p);pop()
}
function tick(x,y,size,col,p=1){
 if(!p)return;push(x,y,size/50);c.beginPath();c.moveTo(-19,-1);c.lineTo(-19+min(1,p*3)*13,-1+min(1,p*3)*13)
 if(p>1/3)c.lineTo(-6+(p*1.5-.5)*26,12-(p*1.5-.5)*26);paint(col,7);pop()
}
function network(i,x,y,size){
 push(x,y,size/100)
 box(-50,-50,100,100,i?ink:ramp(-40,54,15,-57,'#ffc342','#fc343f','#da1681','#6f40eb'),29)
 if(i){push(-44,-44,3.67);c.strokeStyle='white';c.lineWidth=1.65;c.stroke(path('M20 8C19 4 16 2 12 2 6 2 3 6 3 12s3 10 9 10c9 0 12-10 1-10-6 0-6 6-1 6 5 0 6-15-3-10'));pop()}
 else{box(-31,-31,62,62,'white',18,6.2);disc(0,0,15,'white',6);disc(18,-18,4.2,'white')}
 pop()
}
function art(id,x,y,w,r=44,angle=0,key=id,sh=true){
 push(x,y,1,angle)
 if(sh){shadow(26,50,'#21122d3b');box(-w/2,-w/2,w,w,milk,r);clear()}
 clip(-w/2,-w/2,w,w,r);picture(id,-w/2,-w/2,w);pop()
}
function headline(str,y,size,p,col=ink){
 if(p<=0)return
 push(X,y+(1-p)*120);alpha(p*2)
 text(str,0,0,size,col,730,-.077);pop()
}
function burst(t,start,x,y,n=16){
 let f=prog(t,start,start+.8);if(!f||f>=1)return
 for(let i=0;i<n;i++){
  let a=i*T/n, r=(1-(1-f)**3)*(365+(i*97)%280)
  push(x+r*cos(a),y+r*sin(a)+100*f*f,1-f*f,a+f*2)
  box(-13,-29,26,58,[orange,'#7965f7','#ffbf56',mint][i%4],8);pop()
 }
}
const choiceNames=['Latte selfie','Espresso pour','Coconut latte']
let choice=0, hour=20, playingDemo=false
const nameOf=i=>i?'Threads':'Instagram'
function intro(t){
 let retract=sm(t,0,1.18), grab=sm(t,1.48,1.72),drop=sm(t,1.69,2.5),j=spring(t,2.5,3.06),zoom=sm(t,2.53,3.0)
 let x=540-170*sin(drop*PI),y=965-80*grab+363*drop-zoom*277
 let w=lerp(2170,652,1-(1-prog(t,0,1.19))**2.8)-68*grab-294*drop+42*j
 let side=sm(t,.48,1.27),fade=sm(t,1.52,2.18)
 push(540,960,1+.86*zoom);c.translate(-540,-960)
 push(0,-603*fade);brand(X,167,.75);headline('Schedule your',382,129,out(t,.15,.84));headline('social posts.',520,129,out(t,.25,.98));pop()
 for(let d of [-1,1])art((choice+(d==1?2:1))%3,X+d*(940-side*303+fade*610),1064+(1-side)*590,552,50,d*(.18+.4*fade))
 push(X,1470-222*drop+520*(1-side)-277*zoom,1+.045*sin(drop*PI))
 alpha(1-sm(t,2.57,2.95));c.setLineDash([19,23]);box(-342,-192,684,384,drop>.54?orange:'#9d9a96',60,6);c.setLineDash([])
 push();alpha(1-sm(t,1.8,2.26))
 disc(0,-42,58,ink);line(-23,-42,23,-42,milk,7);line(0,-65,0,-19,milk,7);text(playingDemo?'Drop here':'New post',0,102,58,ink,620);pop();pop()
 let key=choice
 art(choice,x,y,w,w*.08,.095*(1-retract)-.22*sin(PI*drop),key)
 burst(t,2.5,X,1248-277*zoom)
 let pick=sm(t,.66,1.53),release=sm(t,2.54,3)
 let cx=x+125+575*(1-pick)+release*630,cy=y+116+440*(1-pick)+190*release
 if(!playingDemo){ripple(t,665,1067,1.5);cursor(cx,cy,1.12,-.18+sin(drop*PI)*.32,grab*(1-j))}
 pop()
}
function card(i,t,p){
 let y=lerp(980,i?1198:714,p),k=sm(t,3.0,3.44),a=i?5.25:3.75,on=spring(t,a,a+.5)
 push(X,y,1+on*.024,(i?1:-1)*.085*sin(p*PI))
 let b=lerp(300,447,p),h=lerp(300,203,p)
 shadow(21,48,'#36293f20');box(-b,-h,2*b,2*h,milk,56);clear()
 box(-b,-h,b*2,h*2,on>.05?'#ff8552':'#deddd9',56,3)
 let s=lerp(610,282,p)
 art(choice,-p*276,0,s,42,0,choice,false)
 push();alpha(sm(p,.6,1))
 network(i,-60,-118,72)
 text(nameOf(i),-2,-100,50,ink,730,-.049,'left')
 disc(365,-118,33,on>0?orange:'#e4e2dc');tick(365,-118,42,'white',sm(t,a,a+.18))
 let copy=i?['Lagos, would you','pay ₦6,000 for','this iced latte?']:['2 espresso shots.','1 cup coconut milk.','Pour over ice.']
 if(playingDemo&&alt[i])copy=i?['Which goes in first,','the ice or the','espresso?']:['My latte trick?','Freeze coffee into','ice cubes.']
 let type=prog(t,a+.078,a+.73)*copy.join('').length
 if(t<a+.066)text('Add caption…',-94,55,44,'#85848a',460,-.04,'left')
 for(let l=0;l<copy.length;l++){
  let line=copy[l],n=max(0,floor(type)),y=-5+l*65
  let ww=text(line.slice(0,n),-94,y,52,ink,540,-.046,'left')
  if(t>a+.066&&type>=0&&type<line.length)box(-89+ww,y-42,5,51,orange,2)
  type-=line.length
 }
 pop();pop()
}
function split(t){
 let p=spring(t,3,3.97),intro=sm(t,3,3.44),away=sm(t,6.89,7.5),shift=sm(t,4.54,5.29)
 let scale=1+sm(t,3.66,4.11)*.051-sm(t,5.94,6.55)*.051
 push(X,960,scale);c.translate(-X,-960)
 let offset=-(scale-1)*647+sin(shift*PI)*18
 push(offset,(1-shift*2)*(scale-1)*545)
 push(-offset,-310*away,1/scale);c.translate(X*(scale-1),0);headline('One photo.',286,134,out(t,3.03,3.48));headline('Two captions.',420,134,out(t,3.12,3.57));pop()
 for(let i=0;i<2;i++)card(i,t,p)
 pop()
 let cta=spring(t,5.95,6.62),hit=sm(t,6.79,7)-sm(t,7,7.21)
 let yy=1560+561*(1-cta)
 push(X,yy,1-.09*hit)
 box(-288,-86,576,172,ink,86);text('Set time',-43,24,68,milk,650)
 line(135,0,198,0,orange,10);line(169,-29,198,0,orange,10);line(169,29,198,0,orange,10);pop()
 if(!playingDemo){
  let go=sm(t,3.16,3.74),end=sm(t,6,6.96)
  let xx=lerp(914+offset-93*sin(shift*PI),675,end)+450*(1-go),cy=lerp(600+484*shift+(1-shift*2)*(scale-1)*545,1556,end)+204*(1-go)
  let press=0
  for(let a of [3.75,5.25,7]){press+=sm(t,a-.1,a)-sm(t,a,a+.21);ripple(t,xx,cy,a)}
  cursor(xx,cy,.78+.23*end,-.13+.25*sin(shift*PI),press)
 }
 pop()
}
function hills(y,f,depth,drift,seed){
 c.fillStyle=f;c.beginPath();c.moveTo(-10,2040)
 for(let x=-10;x<=1090;x+=3){
  let q=(x+seed+drift)/185, h=0
  for(let j=0;j<8;j++)h+=sin(q*(1<<j)+j*15.79)/pow(1.92,j)
  c.lineTo(x,y+h*depth)
 }c.lineTo(1090,2040);c.fill()
}
function fmt(v){
 let minutes=round(v*60),h=floor(minutes/60)%12||12
 return [h+':'+String(minutes%60).padStart(2,'0'),minutes<720?'AM':'PM']
}
function face(t){
 let p=sm(t,8.06,10.32),h=lerp(16,hour,p),night=sm(h,16,20)
 let bg=ramp(0,0,0,1760,tint([133,168,234],[12,12,33],night),tint([255,219,186],[59,53,118],night),tint([254,139,85],[210,111,124],night))
 box(0,0,W,H,bg)
 for(let i=0;i<66;i++){
  push();alpha(night*(.6+.32*sin(i*34+t*3)));disc((i*7631)%1079,(i*i*269+131)%1170,i%3+1,'white');pop()
 }
 hills(1266,tint([233,134,96],[75,62,122],night),85,night*80,234)
 hills(1350,tint([191,83,55],[45,38,86],night),85,night*125,500)
 hills(1480,tint([94,44,43],[27,23,54],night),125,night*210,137)
 hills(1620,tint([52,29,37],[15,13,35],night),135,night*300,487)
 let col=tint([29,25,39],[255,255,245],sm(night,.41,.5))
 let f=out(t,7.18,7.95),theta=(h-18)*PI/3.75,a=sm(t,10.95,11.58)
 push(X,790+(1-f)*420,1+(1-f)*1.1)
 let R=406
 for(let i=-48;i<=48;i++){
   let phi=PI*i/60,thick=i%6==0
   push(0,0,1,phi);alpha((thick?.9:.48)*cl((48-abs(i))/7+.05))
   line(0,-R,0,-R+(thick?51:24),col,thick?7:4);pop()
 }
 let [main,suffix]=fmt(h)
 let sx=R*sin(theta),sy=-R*cos(theta)
 push(sx,sy,1+.07*sin(p*PI),p*PI*.58)
 shadow(13,37,'#ea5a1855')
 disc(0,0,80,tint([255,95,13],[255,243,199],night));clear()
 for(let i=0;i<12;i++){push(0,0,1,i*T/12);alpha(1-night);line(0,94,0,116,orange,8);pop()}
 if(night){push();clip(-80,-80,160,160,80);disc(15+106*(1-night),-35,73,tint([130,150,212],[30,28,65],night));pop()}
 pop()
 text('Today',0,-131,64,col,570,-.045)
 text(main,0,77,212,col,690,-.085)
 text(suffix,0,170,66,col,700,-.04)
 box(-196,376,392,99,'#161523bb',52);text('Lagos  ·  WAT',0,443,47,milk,640,-.022)
 pop()
 let click=sm(t,11.28,11.5)-sm(t,11.5,11.75)
 let ready=spring(t,9.76,10.53)
 push(X,1470+627*(1-ready),1-.11*click)
 shadow(20,48,'#0f0b2138');box(-375,-102,750,204,'#b4320c',112);clear()
 box(-375,-112,750,202,ramp(0,-112,0,90,'#ff813e',orange),110)
 text('Schedule both',0,14,76,milk,690);pop()
 if(!playingDemo){
  let l=sm(t,7.52,8.04),m=sm(t,10.34,11.44),x=lerp(X+sx+8,761,m)+380*(1-l)-180*sin(m*PI),y=lerp(790+sy+49,1485,m)+1156*(1-l)
  if(l>0){ripple(t,x,y,8.06,milk);cursor(x,y,1.02,l*.21-.23-.4*sin(p*PI),l-sm(t,10.25,10.55)+click)}
 }
}
function result(t){
 let done=sm(t,14.55,15.28),reveal=spring(t,11.8,12.6),shrink=e(t,12.25,12.92)
 box(0,0,W,H,paper)
 let [time,ampm]=fmt(hour)
 push(X,960-541*shrink-950*done,1+2*(1-shrink))
 disc(0,0,123,ink);tick(0,0,149,mint,sm(t,11.79,12.2))
 pop()
 push(-1190*done,0);alpha(sm(t,12.49,12.8))
 headline('Scheduled.',756,167,shrink)
 push();alpha(shrink);text('Today at '+time+' '+ampm+'  ·  Lagos',X,873,61,ink,470,-.037);pop();pop()
 for(let i=0;i<2;i++){
  let a=12.51+i*.3,f=spring(t,a,a+.89),fly=e(t,14.56+.11*i,15.32+.11*i)
  let x=540+(1-f)*1210*(i?-1:1)+(i?1:-1)*fly*1300
  push(x,1100+i*273,1,(1-f)*.26+fly*.3)
  shadow(19,48,'#140f2819');box(-426,-118,852,236,milk,55);clear()
  art(choice,-305,0,170,32,0,choice,false)
  network(i,-223,60,74)
  text(nameOf(i),-132,-4,59,ink,680,-.04,'left');text(time+' '+ampm,-132,61,43,'#5f606a',520,-.019,'left')
  disc(309,0,54,mint);tick(309,0,58,'#114f39',sm(t,a+.24,a+.46))
  pop()
 }
 burst(t,11.85,X,960,24)
}
function end(t){
 let mid=sm(t,14.83,15.55),settle=e(t,15.45,16.32),f=spring(t,15.22,16.22)
 box(0,0,W,H,paper)
 let x=540-301*settle
 push(x,960-33*settle,1,lerp(-PI*1.24,0,out(t,14.99,15.84)))
 sign(0,0,(1-mid)*2800+lerp(519,215,settle),2*f-1);pop()
 push();alpha(sm(settle,.12,.52));clip(x+98,680,900,460,0);text('QFold',630-697*(1-settle),997,211,ink,800,-.067,'center','M');pop()
 let tag=out(t,16.01,16.79);push();alpha(tag);text('Your social media scheduler.',X,1154+112*(1-tag),64,ink,540,-.047);pop()
}
function iris(x,y,f,fn){
 push();c.beginPath();c.arc(x,y,1880*f,0,T);c.clip();fn();pop()
}
function workflow(t){
 let k=cv.width/1080
 c.setTransform(k,0,0,k,0,0);c.lineCap=c.lineJoin='round';c.imageSmoothingQuality='high'
 box(0,0,W,H,ramp(0,0,W,H,'#fdfbf7','#f2f1ee','#e4e4e8'))
 if(t<3)intro(t)
 else if(t<7.47){split(t);if(t>7)iris(670,1560,sm(t,7,7.47),()=>face(t))}
 else if(t<11.98){
  face(t)
  if(t>11.5){disc(730,1470,1800*sm(t,11.5,11.93),orange);iris(730,1470,sm(t,11.6,11.98),()=>result(t))}
 }else if(t<15.28){result(t);if(t>14.87)iris(540,960,sm(t,14.87,15.28),()=>end(t))}
 else end(t)
}
// Sprite 0 is the post. Sheet 1 contains the pour, overhead, on-set and off-duty stills.
function picture(id,x,y,w){
 if(!id){c.drawImage(images[0],x,y,w,w);return}
 let sheet=images[1],h=sheet.width/2
 c.drawImage(sheet,(id-1)%2*h+3,floor((id-1)/2)*h+3,h-6,h-6,x,y,w,w)
}
function badge(x,y,col='white'){
 push(x,y);shadow(5,13,'#26140155');brand(0,0,.635,col);clear();pop()
}
function opening(t){
 // A full-height view through a phone viewfinder. Three shutter cuts.
 let shot=t<1.25?3:t<1.63?1:t<1.96?2:0
 let size=shot==0?2170:shot==3?2010-90*sm(t,0,1.25):2020+48*sin(t*9)
 let dx=shot==3?99-48*sm(t,0,1.24):shot==1?94:shot==2?-171:0
 let theta=shot==0?.095:0
 push(X+dx,shot==0?951:960,1,theta);picture(shot,-size/2,-size/2,size);pop()
 let opacity=1-sm(t,2.26,2.5)
 push();alpha(opacity)
 box(0,0,W,H,ramp(0,0,0,H,'#12050093','#11050000','#11050006','#12060093','#100602df'))
 badge(225,172)
 push(845,154);box(-105,-47,210,94,'#12090390',47);disc(-59,0,14,'#ff6123');text('REC',20,16,44,milk,680,-.018);pop()
 for(let d of [-1,1])for(let f of [-1,1]){
  push(540+d*457,717+f*407);alpha(.8);line(0,0,0,-f*73,milk,5);line(0,0,-d*73,0,milk,5);pop()
 }
 let a=out(t,-.24,.4),b=out(t,.52,1.01)
 push(84,1330+(1-a)*120);alpha(a);text('I log off at 6.',0,0,148,milk,725,-.075,'left');pop()
 push(78,1500+(1-b)*110,1,-.036);alpha(b)
 box(-7,-133,837,183,orange,33);text('I post at 8.',30,7,165,milk,755,-.068,'left');pop()
 pop()
}
function evening(t){
 let w=1940+107*sm(t,20.6,23.9)
 picture(4,590-w*.5,960-w*.5,w)
 box(0,0,W,H,ramp(0,0,0,H,'#060314b3','#08031a00','#0d081611','#100815a8','#0b0813ee'))
 badge(228,165)
 text('8:00 PM  ·  Lagos',982,183,50,milk,670,-.04,'right')
 let a=out(t,20.93,21.52)
 push(X,1231+80*(1-a));alpha(a)
 text('QFold posts for me.',0,0,103,milk,730,-.066);pop()
 for(let i=0;i<2;i++){
  let p=spring(t,21.38+i*.47,22.12+i*.47)
  if(!p)continue
  push(X,1380+i*177+(1-p)*260,.94+.06*p);alpha(p)
  shadow(18,45,'#0b03183b');box(-434,-75,868,150,'#fffef9f2',49);clear()
  network(i,-347,0,88);text(nameOf(i),-272,18,59,ink,700,-.048,'left')
  disc(139,0,31,'#177052');tick(139,0,33,milk,cl(p));text('Posted',194,17,51,'#115337',680,-.04,'left')
  pop()
 }
 deliveryBadge(t)
}
function baseline(t){
 if(playingDemo){workflow(t);return}
 let k=cv.width/W;c.setTransform(k,0,0,k,0,0);c.lineJoin=c.lineCap='round';c.imageSmoothingQuality='high'
 if(t<2.5){opening(t);return}
 if(t<20.7){
  // Let the reveal and both completed captions breathe before the next tap.
  let u=t-2.5
  if(t>=3.5&&t<5)u=1+(t-3.5)/3
  else if(t>=5&&t<7.25)u=t-3.5
  else if(t>=7.25&&t<10.25)u=3.75+(t-7.25)*.5
  else if(t>=10.25&&t<13.25)u=5.25+(t-10.25)*.5
  else if(t>=13.25)u=t-6.5
  workflow(u)
  return
 }
 if(t<23.93){
  if(t<21.16){workflow(14.2);iris(X,940,sm(t,20.7,21.16),()=>evening(t))}
  else evening(t)
  if(t>23.5)iris(X,960,sm(t,23.5,23.93),()=>end(14.87+(t-23.5)*1.29))
 }else end(14.87+(t-23.5)*1.29)
}
