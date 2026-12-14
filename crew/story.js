// QFold / Creator Day. Seconds from the first frame. Orange = direct manipulation.
const plum='#191631',violet='#bcb3ff',ok='#106847',muted='#676570'
function panel(x,y,w,h,col=milk,r=56,depth=1){
 if(depth)shadow(18,57,'#29204020')
 box(x,y,w,h,col,r);clear()
}
function backdrop(){
 box(0,0,W,H,ramp(98,0,935,1920,'#fbfaf6','#f4f2ef','#e6e5ec'))
}
function label(str,x,y,size,col=ink,wt=615){
 return text(str,x,y,size,col,wt,-.038,'left')
}
function pill(str,x,y,w,bg,fg=ink,sz=44){
 box(x-w/2,y-51,w,102,bg,51)
 text(str,x,y+sz*.34,sz,fg,670,-.034)
}
function hit(t,time,x,y,size=.94){
 if(t<time-.67||t>time+.6)return
 let a=sm(t,time-.67,time),b=sm(t,time+.09,time+.6)
 ripple(t,x,y,time)
 cursor(x+620*(1-a)+500*b,y+315*(1-a)+520*b,size,-.16+.14*(a-b),sm(t,time-.1,time)-sm(t,time,time+.18))
}
function typed(str,x,y,n,col,t,a,b){
 let f=prog(t,a,b)
 let w=label(str.slice(0,floor(str.length*f)),x,y,n,col,570)
 if(f>0&&f<1)box(x+w+6,y-n*.83,5,n,orange,2)
}
function oot(x,y,w,h,r=36,shift=.5,zoom=1){
 let img=images[2],iw=max(w,h*img.width/img.height)*zoom,ih=iw*img.height/img.width
 push();clip(x,y,w,h,r)
 c.drawImage(img,x+(w-iw)*.5,y+(h-ih)*shift,iw,ih)
 pop()
}
function tik(x,y,z){
 push(x,y,z/100);box(-50,-50,100,100,ink,25)
 let d=path('M14 3h2q1 5 5 5v3l-5-1v6a6 6 0 1 1-6-6v3a3 3 0 1 0 3 3V3Z')
 for(let a of [-1,1,0]){push(-46+a*3,-46+a*3,3.8);c.fillStyle=a<0?'#38faf6':a?'#ff2c50':'white';c.fill(d);pop()}
 pop()
}
function review(t){
 backdrop()
 let f=out(t,18,18.75),g=sm(t,21.6,21.86)
 push(0,(1-f)*280)
 brand(X,172,.61)
 headline('Review your',385,123,f);headline('draft.',518,137,f)
 panel(91,623,898,738)
 art(0,306,848,322,45,0,0,false)
 label('#12   /   Photo',516,754,47,muted)
 label('Friday',516,861,76,ink,715)
 label('8 PM · Lagos',516,954,57,ink,520)
 line(151,1069,929,1069,'#e5e4e3',3)
 for(let i=0;i<2;i++){
  let x=189+i*425
  network(i,x,1206,87)
  label(nameOf(i),x+62,1225,49,ink,671)
 }
 let s=1-.08*(sm(t,21.42,21.6)-sm(t,21.6,21.86))
 push(X,1536,s)
 box(-396,-98,792,196,ink,100)
 text('Confirm schedule',0,23,68,milk,655)
 if(g>0){push();alpha(g);box(-396,-98,792,196,mint,100);tick(-165,0,57,ok,g);text('Scheduled',43,21,64,ok,700);pop()}
 pop();pop()
 hit(t,21.6,777,1583)
 burst(t,21.65,X,1425,15)
}
function planner(t){
 backdrop()
 let change=e(t,25.3,26.08),active=4+change
 brand(X,176,.62)
 headline('Plan your week.',407,119,out(t,22.66,23.38))
 let days=['M','T','W','T','F','S','S']
 push(0,0)
 box(64,509,952,252,milk,62)
 box(88+active*132,530,113,210,ink,52)
 for(let i=0;i<7;i++){
  let x=144+i*132,col=abs(i-active)<.49?milk:ink
  text(days[i],x,601,41,col,570);text(String(8+i),x,696,61,col,701)
  if(i==4||i==5)disc(x,720,8,orange)
 }
 pop()
 function day(i){
  push(1090*(i-change),0)
  label(i?'Saturday, 13 June':'Friday, 12 June',93,906,62,ink,680)
  for(let n=0;n<2;n++){
   let y=1110+n*298
   push(X,y)
   panel(-446,-127,892,254)
   if(i)oot(-413,-94,179,188,29,.29)
   else art(0,-325,0,184,33,0,0,false)
   if(i&&n)tik(-247,65,80);else network(i?0:n,-247,65,80)
   let first=i?(n?'TikTok':'Instagram'):nameOf(n),kind=i?(n?'Manual':'Draft'):'Scheduled'
   label(first,-159,-21,57,ink,710)
   label(i?(n?'10:15 AM':'Reel #13'):'8:00 PM',-159,63,47,muted,560)
   pill(kind,285,13,i?245:257,i?n?'#ffead1':'#eee9ff':mint,i?n?'#864013':'#553b96':ok,41)
   pop()
  }
  pop()
 }
 day(0);day(1)
 text('Africa/Lagos  ·  WAT',X,1690,45,muted,520,-.02)
 hit(t,25.3,806,634,.81)
}
function orbit(x,y,s,t,col=violet){
 push(x,y,s)
 for(let j=0;j<3;j++){
  push(0,0,1,t*1.56+j*PI/3,.47);disc(0,0,68,col,6);pop()
 }
 disc(0,0,19,milk);pop()
}
function agent(t){
 box(0,0,W,H,ramp(0,0,800,1750,'#131020','#24213f','#433768'))
 let joined=sm(t,29.14,30.16)
 for(let i=0;i<4;i++){
  push(540,428,1,.1+t*.05,.51);alpha(.12);disc(0,0,502+i*112+26*sin(t+.8*i),violet,3);pop()
 }
 headline('Connect your',272,122,out(t,28.54,29.19),milk)
 headline('own agent.',396,122,out(t,28.67,29.27),milk)
 line(328,601,753,601,'#635886',5)
 for(let j=0;j<5;j++)disc(354+((j*79+t*260)%376),601,10,violet)
 for(let d of [-1,1]){
  let x=540+d*(302-85*joined)
  disc(x,601,104,d==1?milk:'#544698')
  if(d==1)sign(x,601,139);else orbit(x,601,1,t)
 }
 pill(joined>=.98?'MCP connected':'Connecting…',X,808,451,joined>=.98?mint:violet,ink,46)
 let m=out(t,30.38,30.94)
 push(0,420*(1-m));alpha(m)
 panel(169,934,829,278,violet,57,0)
 typed('Schedule draft #13 for',228,1048,62,ink,t,30.69,31.56)
 typed('10 AM tomorrow in Lagos.',228,1131,60,ink,t,31.56,32.55)
 pop()
 let h=out(t,32.79,33.47)
 push(0,148*(1-h));alpha(h)
 panel(83,1288,863,315,milk,57,0)
 if(t<33.61){for(let i=0;i<3;i++)disc(429+i*83,1441+22*sin(t*12+i),18,ink)}
 else{
  oot(122,1330,176,231,29,.25);network(0,291,1534,71)
  label('Reel #13',355,1394,64,ink,725);bot(1,869,1356,115,t)
  label('Saturday · 10 AM',355,1469,55,ink,531)
  tick(376,1538,46,ok,sm(t,33.63,33.88));label('Scheduled',420,1555,50,ok,690)
 }
 pop()
}
function inbox(t){
 box(0,0,W,H,ramp(0,0,650,1920,'#fff1d8','#fcf6ef','#f5f0ec'))
 let a=out(t,39.58,40.27)
 push(0,130*(1-a));alpha(a)
 text('Saturday  ·  9 AM',X,201,52,'#934320',647,-.025)
 headline('Reply in your',381,126,a);headline('own words.',510,126,a)
 pop()
 let f=out(t,40.2,40.65)
 push(-988*(1-f),0)
 panel(82,626,853,311,milk,61)
 bot(0,191,719,147,t);network(0,250,761,56)
 label('Pip',303,742,57,ink,730)
 label('New comment',502,740,46,muted)
 label('Can I use oat milk?',148,866,78,ink,575)
 pop()
 let b=out(t,41.48,42.06)
 push(0,246*(1-b));alpha(b)
 let q=sm(t,44.61,44.9),sent=sm(t,46.05,46.29)
 panel(144,1010,847,338,tint([255,254,250],[255,216,190],q),56)
 disc(238,1105,48,milk);art(0,238,1105,93,46,0,0,false)
 label(q>.6?'Your reply':'Write a reply',313,1124,50,ink,680)
 typed('Yes! My oat latte reel',200,1223,66,ink,t,41.99,43.12)
 typed('drops at 10 today.',200,1302,66,ink,t,43.12,43.95)
 push(X,1518,1-.09*(sm(t,44.45,44.61)-q+sm(t,45.9,46.05)-sent))
 box(-326,-86,652,172,sent>.4?mint:q>.55?orange:ink,90)
 text(sent>.4?'Reply sent':q>.55?'Send reply':'Review reply',0,21,63,sent>.4?ok:milk,690)
 pop();pop()
 hit(t,44.61,731,1557,.78);hit(t,46.05,731,1557,.78)
}
function reel(t){
 oot(0,0,W,H,0,.46,1.13-.115*sm(t,47.14,49.92))
 box(0,0,W,H,ramp(0,0,0,H,'#280f0472','#12050000','#1807041a','#150602b5'))
 badge(228,165)
 let p=spring(t,47.86,48.58)
 push(X,1486+690*(1-p))
 panel(-433,-117,866,234,'#fffefaee',64)
 bot(2,-322,0,164,t);network(0,-256,53,69);label('Instagram Reel',-179,-6,54,ink,692)
 label('Posted at 10 AM',-179,67,47,ok,563)
 disc(313,0,56,mint);tick(313,0,62,ok,sm(t,48.05,48.39))
 pop()
}
function handoff(t){
 box(0,0,W,H,ramp(0,0,0,H,'#17171e','#24232f','#141417'))
 let start=out(t,49.66,50.3)
 headline('Get a reminder.',295,112,start,milk)
 headline('Post in TikTok.',432,113,out(t,49.79,50.46),milk)
 push(0,310*(1-start))
 panel(80,588,920,1019,milk,69,0)
 bot(1,197,703,150,t);tik(252,771,64)
 label('Ready to post in TikTok',302,705,54,ink,705)
 label('Orbit  ·  10:15 AM Lagos',302,779,45,muted,535)
 oot(137,894,296,524,42,.5,1)
 disc(283,1157,55,'#0b0625a0');push(274,1156);c.fillStyle=milk;c.fill(path('M-6 -23L27 0L-6 23Z'));pop()
 label('My iced oat',486,956,64,ink,655);label('latte in 15s.',486,1034,64,ink,655)
 for(let i=0;i<2;i++){
  let a=i?53.66:52.05,f=sm(t,a,a+.28)
  push(709,1194+176*i,1-.08*(sm(t,a-.13,a)-f))
  box(-227,-71,454,142,f>.5?mint:i?ink:'#e9e6f2',70)
  text(f>.5?(i?'Video saved':'Copied'):i?'Download MP4':'Copy caption',0,17,49,f>.5?ok:i?milk:ink,670,-.038)
  pop()
 }
 text('Confirm in QFold after you post.',540,1527,45,muted,553,-.03)
 pop()
 hit(t,52.05,835,1228,.79);hit(t,53.66,835,1412,.79)
}
function lens(fn,t){
 let z=0,cy=960
 if(fn==review){z=.044*sm(t,18.8,21.14);cy=1370}
 if(fn==agent){z=.042*sm(t,30.5,34.5);cy=1380}
 if(fn==inbox){z=.055*sm(t,41.1,44.6);cy=1340}
 if(fn==handoff){z=.052*sm(t,50.6,53.66);cy=1300}
 push(X,cy,1+z);c.translate(-X,-cy);fn(t);pop()
}
function story(t){
 // Interlocking scene edges. Incoming surfaces cover the frame before the handoff.
 let seq=[[18,review],[22.62,planner],[28.38,agent],[35.6,v=>evening(v-14.89)],[39.34,inbox],[47.02,reel],[49.56,handoff],[55.68,v=>end(14.87+(v-55.68)*1.08)]]
 let i=seq.findLastIndex(([time])=>time<=t)
 let [at,fn]=seq[i],u=sm(t,at,at+.54)
 if(i==0&&t<18.49){face(11.5);disc(730,1470,1800*sm(t,18,18.43),orange);iris(730,1470,sm(t,18.1,18.48),()=>review(t));return}
 if(!i||u==1){lens(fn,t);return}
 let prev=seq[i-1][1]
 if(i==1||i==4||i==6){
  push(0,-u*H);clip(0,0,W,H,0);lens(prev,t);pop()
  push(0,(1-u)*H);clip(0,0,W,H,0);fn(t);pop()
 }else{
  lens(prev,t);iris(i==2?352:X,i==2?1130:960,u,()=>fn(t))
 }
}
