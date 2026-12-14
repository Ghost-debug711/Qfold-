// QFold alert companions from the studio UI. Sizes in design pixels.
const cast=['Pip','Orbit','Bloom']
const hues=[['#ffdf79','#ff6c27','#751e38'],['#edd7ff','#9062ff','#331485'],['#edff9b','#4eebbf','#104f60']]
function bot(i,x,y,w,t,pulse=0){
 let ph=t*3.64+i*1.68,k=w/200
 push(x,y+(sin(ph)*5-16*pulse)*k,k*(1+.04*pulse),.06*sin(ph+.4),k*(1+.11*pulse))
 const r=[82,72,64][i],h=hues[i]
 if(i==2){
  for(let j=0;j<6;j++){
   let a=j*PI/3-PI/2+.12*sin(ph),u=cos(a)*55,v=sin(a)*55
   disc(u,v,42,ramp(u-15,v-38,u+9,v+45,['#91fbb6','#6dfbc4','#40ddbf','#24b8a8','#4ae7b6','#91fbb6'][j],'#1d9b8c'))
  }
 }
 if(i==0)disc(71, -80+sin(ph+.38)*7,19,ramp(71,-97,71,-60,'#ffebab','#ffae3b'))
 let g=c.createRadialGradient(-.34*r,-.51*r,0,-.28*r,-.34*r,1.52*r)
 h.forEach((z,n)=>g.addColorStop([0,.57,1][n],z))
 push(0,0,1,i?0:-.16)
 if(i==0)box(-r,-r,2*r,2*r,g,[r,r,r*.84,r*.56]);else disc(0,0,r,g)
 let shine=c.createRadialGradient(-.43*r,-.57*r,0,-.43*r,-.57*r,r*.48)
 shine.addColorStop(0,'#ffffffad');shine.addColorStop(1,'#ffffff00')
 disc(-.43*r,-.57*r,r*.46,shine)
 pop()
 if(i==1){
  push(0,14,1,-.28+.1*sin(ph))
  c.beginPath();c.ellipse(0,0,99,32,0,-.61,PI+.43);paint('#9671dc',12)
  c.beginPath();c.ellipse(0,-3,99,32,0,-.61,PI+.43);paint('#f4e8ff',9);pop()
 }
 let blink=1-.9*pow(max(0,cos(3.3*t+2.2*i)),180)
 push(3*sin(ph*.83),-8+3*cos(ph),1,.07)
 for(let d of [-1,1]){
  push(d*23,0,1,0,blink)
  c.beginPath();c.ellipse(0,0,10,22,0,0,T);paint('#211b2d');disc(-2,-10,4.5,'white');pop()
 }
 pop();pop()
}
function crewScene(t){
 box(0,0,W,H,ramp(0,0,830,H,'#211934','#181522','#312346'))
 for(let j=0;j<3;j++){
  push(535,912,1,-.33,.65);alpha(.095)
  disc(0,0,686+j*156+12*sin(t*3+j),'#c9baff',3);pop()
 }
 brand(X,174,.65,milk)
 headline('Choose your',389,133,out(t,.01,.53),milk)
 headline('alert crew.',525,139,out(t,.07,.6),milk)
 const events=['New comments','Agent activity','Published posts']
 for(let i=0;i<3;i++){
  let a=.86+.57*i,enter=spring(t,.22+i*.13,.98+i*.13),on=sm(t,a-.08,a+.16)
  let y=788+i*305,pulse=sin(PI*prog(t,a,a+.42))
  if(enter<=0)continue
  push(X+(1-enter)*1160,y,1+.025*pulse)
  box(-438,-130,876,260,'#fffcf6',66)
  bot(i,-292,0,204,t,pulse)
  text(cast[i],-133,-7,72,ink,742,-.058,'left')
  text(events[i],-132,63,48,'#514f5a',527,-.039,'left')
  box(241,-49,148,98,tint([223,221,226],[[255,111,47],[131,86,241],[32,170,137]][i],on),49)
  disc(291+48*on,0,38,'white');tick(339,0,40, ['#ef5a14','#744bec','#168267'][i],on)
  pop()
 }
 let l=out(t,.21,.86)-sm(t,2.14,2.6),y=788+305*(sm(t,.98,1.43)+sm(t,1.56,2))
 let press=0
 for(let i=0;i<3;i++){
  let a=.86+.57*i
  ripple(t,867,788+305*i,a,'#f8893b')
  press+=sm(t,a-.09,a)-sm(t,a,a+.15)
 }
 cursor(869+375*(1-l),y+38+190*(1-l),.73,-.22,press)
 text('In-app notifications',X,1686,50,'#e0d5ef',560,-.021)
}
function deliveryBadge(t){
 let f=spring(t,21.19,21.9)
 if(f<=0)return
 push(X,1028,.9);alpha(f)
 box(-274,-81,548,156,'#171123de',83)
 bot(2,-177,0,120*f,t)
 text('Bloom',-79,-9,49,milk,740,-.04,'left')
 text('Post updates',-79,40,39,'#c4ffe5',568,-.03,'left')
 pop()
}
