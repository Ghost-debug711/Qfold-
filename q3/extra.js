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
 let shot=t<1.24?3:t<1.63?1:t<1.96?2:0
 let size=shot==0?2170:shot==3?2010-90*sm(t,0,1.25):2020+48*sin(t*9)
 let dx=shot==3?139-64*sm(t,0,1.24):shot==1?94:shot==2?-171:0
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
 text('8:00 PM',982,191,56,milk,670,-.04,'right')
 let a=out(t,20.93,21.52)
 push(X,1164+80*(1-a));alpha(a)
 text('Movie night.',0,0,145,milk,730,-.073);pop()
 for(let i=0;i<2;i++){
  let p=spring(t,21.38+i*.47,22.12+i*.47)
  if(!p)continue
  push(X,1320+i*177+(1-p)*260,.94+.06*p);alpha(p)
  shadow(18,45,'#0b03183b');box(-434,-75,868,150,'#fffef9f2',49);clear()
  network(i,-347,0,88);text(nameOf(i),-272,18,59,ink,700,-.048,'left')
  disc(139,0,31,'#177052');tick(139,0,33,milk,cl(p));text('Posted',194,17,51,'#115337',680,-.04,'left')
  pop()
 }
}
function render(t){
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
  if(t>23.5)iris(X,960,sm(t,23.5,23.93),()=>end(t-8.63))
 }else end(t-8.63)
}
