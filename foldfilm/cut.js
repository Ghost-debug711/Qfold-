function metal(x,y,w,h,r,l=0){
 let p=x+w,hi=(.5+sin(l)*.35)*h+y
 rect(x-1,y+3,w+3,h+6,grad(x,y,p,y,['#19171a','#97888a','#1a171b','#434047','#151415','#80777a','#15141a']),r)
 rect(x,y,w,h,grad(x,y,p,y+h,['#b0a597','#55515a','#ffebdb','#3e3537','#19191b','#c6c1b5','#625956']),r)
 rect(x+2,y+2,w-4,h-4,grad(x,y,p,y+h,['#4e4b4a','#171315','#312e32','#110d11']),r-1)
 rect(x+3,y+3,w-6,h-6,grad(x,y,p,y+h,['#bab2a7','#25232a','#11131a','#b1a09c']),r-2)
 rect(x+4,y+4,w-8,h-8,'#050609',r-3)
 glow(x+2,hi,5,'#fff7e76a',20)
}
function shadow(x,y,w,h,r,k=1){
 c.save()
 for(let [a,blur,dy] of [[.23,68,40],[.20,15,12]]){
  c.shadowColor='rgba(21,4,14,'+a*k+')';c.shadowBlur=blur/div;c.shadowOffsetY=dy/div
  rect(x,y,w,h,'#1b1522',r)
 }c.restore()
}
function glass(x,y,w,h,r,t){
 c.save();clip(x,y,w,h,r)
 let p=x+w*(.46+sin(t)*.8)
 rect(x,y,w,h,grad(p-w*.6,y,p+w*.45,y+.27*h,['#ffffff12','#ffffff04','#ffffff00','#ffffff0c','#fff5ee00']))
 c.restore()
}
function phone(t,draw){
 // screen 390 x 844 in its native CSS pixel space
 shadow(-208,-43,416,921,61)
 for(let [x,y,w] of [[-211,135,43],[-211,199,64],[-211,275,64],[205,237,91]])rect(x,y,6,w,grad(x,y,x,y+w,['#7e7164','#1e191b','#b9a492']),2)
 metal(-209,-46,418,923,62,t)
 c.save();clip(-195,-32,390,895,48)
 rect(-195,-32,390,895,'#121216')
 draw()
 rect(-195,-33,390,38,'#1c1d23')
 rect(-195,843,390,20,'#1c1d23')
 rect(-41,-26,82,21,'#060608',14);circle(29,-15.5,6,'#13121c');circle(29,-15,3,'#25314b')
 rect(-55,850,110,4,'#e1dfdc',2)
 c.restore();glass(-195,-32,390,895,48,t)
}
function studio(t){
 let cool=sm(t,6.7,8.2),ev=sm(t,10.18,10.99),deep=sm(t,13.16,14.55)
 rect(0,0,W,H,grad(0,0,W*.3,H,['#fff3db','#ffc282','#ee7649','#67263c']))
 opacity(cool,()=>rect(0,0,W,H,grad(0,0,W,H,['#fff9ee','#f6efde','#ffc497'])))
 opacity(ev,()=>rect(0,0,W,H,grad(0,0,W,H,['#241e31','#62263e','#e56137'])))
 opacity(deep,()=>rect(0,0,W,H,grad(0,0,W,H,['#0e1124','#252848','#754d69'])))
 let g=wide?1480:644
 glow(g,cy,950,ev>.5?'#ff9b6a42':'#ffffef4f',1.4)
 c.save();c.translate(g+sin(t*.64)*141,cy+sin(t*.94)*90)
 c.scale(1.08,1.08)
 c.rotate(-.19+.105*sin(t))
 // blunt folded bands, sampled from the QFold symbol
 for(let i=0;i<3;i++) {
  c.save();c.translate(i*380-520,130)
  let alpha=(.09+.075*i)*(1-ev*.31)
  opacity(alpha,()=>{
   poly([[-570,0],[710,-1300],[1080,-1300],[-200,0]],grad(-490,0,290,-870,['#a31e17','#ff854b','#fffbe9']))
   poly([[-570,0],[-200,0],[1080,1300],[710,1300]],grad(-360,0,450,1000,['#fffff6','#fa6b32','#822132']))
  });c.restore()
 }
 c.restore()
}
function hit(t,a,x,y){
 let p=range(t,a-.14,a+.38);if(!p||p==1)return
 opacity(1-p,()=>{
 circle(x,y,19-10*sin(PI*p),'#fffcf5c5')
 c.strokeStyle='#fff8f2';c.lineWidth=1.5;c.beginPath();c.arc(x,y,9+rise(p,0,1)*46,0,7);c.stroke()
 })
}
function world(t){
 let up=move(t,3.84,5.55),night=sm(t,1.64,3.26),off=move(t,6.51,7.57)
 if(up>0)studio(t)
 let z0=H/1440*(1.075-.014*t),z1=(wide?1.05:1.77)*(1+.035*(t-5.5))
 let x=mix(cx,wide?1390:525,up),y=mix(cy,wide?399:1138,up)-off*H*1.7
 let scale=Math.exp(mix(Math.log(z0*1440/296),Math.log(z1),up))
 let tilt=(-.095+sin(t*1.06)*.036)*sin(PI*up*.75)+off*.235
 c.save();c.translate(x,y);c.rotate(tilt);c.scale(scale,scale);c.translate(0,-279)
 if(up>0){
  phone(t,()=>{c.drawImage(img('compose'),-195,0,390,844);rect(-176,131.2,352,295.6,'#1b1a21',12)})
 }
 c.translate(0,279)
 let wid=mix(W/z0,1440,wide?sm(up,0,.26):up),ht=1440
 clip(-wid*296/2880,-148,wid*296/1440,296)
 c.scale(296/1440,296/1440)
 landscape(min(t,5.45),night,1,(-43+t*18)*(1-sm(t,4,5.45)))
 c.restore()
 if(t<4.19){
  const a=wide?278:461,z=wide?144:162
  opacity(1-sm(t,3.77,4.21),()=>logo(cx,wide?107:216,wide?47:53,night>.5?cream:ink))
  heading(t,-.36,2,'Clock out','at six.',cx,a,z,ink,'#91321c')
  heading(t,1.91,4.1,'Post at','eight.',cx,a,z,cream,'#ffc68c')
 }
 if(t>4.12){
  let X=wide?189:540,Y=wide?467:298
  heading(t,4.93,6.95,'One','upload.',X,Y,wide?149:138,ink,'#8b301c',wide?'left':'center')
 }
}
function fillcard(id,t,at,x,y,rot,scale){
 let u=rise(t,at,at+.84),o=sm(t,10.02+(at-7)*.066,10.51+(at-7)*.066)
 if(u<=0||o>=1)return
 let is=id==='ig'
 c.save();c.translate(x+(is?-1:1)*(W*(1-u)+W*o),y+40*(1-u));c.rotate(rot+(1-u)*.15-.16*o);c.scale(scale,scale)
 shadow(-194,-70,388,140,21,.69)
 rect(-195,-71,390,142,grad(-194,-71,194,70,['#737074','#2a232c','#938085']),22)
 rect(-194,-70,388,140,'#101115',21)
 let s=img(id)
 c.save();clip(-178,-51,356,104);c.drawImage(s,-178,-68,356,119)
 let k=range(t,at+.45,at+1.41),L=is?160:232
 let px=-167+L*floor(k*28)/28
 if(k<1){
  rect(px,-10,160-px,41,'#101115')
  rect(px,-8,1.2,20,orange)
 }
 c.restore()
 glass(-194,-70,388,140,21,t)
 c.restore()
}
function copycut(t){
 studio(t)
 const x=wide?1321:531,y=wide?521:1010,size=wide?2.34:2.15
 let X=wide?135:540,Y=wide?488:382
 heading(t,6.83,10.54,'Tailor each','caption.',X,Y,wide?99:132,ink,'#ad421c',wide?'left':'center')
 fillcard('ig',t,6.89,x-41,y-172*size/2+12*sin(t*2),-.047+.018*cos(t),size)
 fillcard('threads',t,7.92,x+35,y+175*size/2+12*sin(t*2+1),.036+.016*cos(t),size)
}
function roll(t){
 studio(t)
 let ent=rise(t,10.54,11.36),exit=sm(t,13.13,13.53)
 let x=wide?1376:535,y=wide?548:1067,scale=wide?2.20:2.18
 heading(t,10.62,13.42,'Set the','time.',wide?156:cx,wide?482:393,wide?143:145,cream,'#ffc78f',wide?'left':'center')
 c.save();c.translate(x,y+(1-ent)*H*1.1-exit*H*1.18);c.rotate((1-ent)*.12-exit*.17)
 c.scale(scale,scale)
 shadow(-196,-168,392,336,32);metal(-197,-169,394,338,32,t);rect(-191,-163,382,326,'#111215',27)
 text('Post time',-161,-119,19,cream,'M',740,-.035,'left')
 text('Africa/Lagos  ·  UTC+1',161,-120,13,'#c1bac3','D',540,-.025,'right')
 rect(-166,-65,332,98,'#292529',18)
 line(-150,-65,150,-65,'#ff97545a',1);line(-150,33,150,33,'#ff97545a',1)
 let pos=18+sm(t,11.14,11.49)+sm(t,11.64,11.99)
 c.save();clip(-160,-101,320,165)
 for(let i=17;i<22;i++){
  let dy=(i-pos)*89
  opacity(1-min(1,abs(i-pos)*.82),()=>text(''+i,-63,12+dy,80,orange,'D',650,-.055))
 }
 text('00',62,12,80,cream,'D',650,-.055);circle(0,-31,4,cream);circle(0,-8,4,cream)
 rect(-160,-101,320,36,grad(0,-101,0,-65,['#111215','#11121500']));rect(-160,34,320,31,grad(0,34,0,65,['#11121500','#111215']))
 c.restore()
 c.save();let k=1-.055*exp(-(((t-13)/.08)**2));c.translate(0,103);c.scale(k,k)
 c.drawImage(img('copy'),53,2035,1064,138,-164,-21,328,42)
 c.restore()
 hit(t,13,97,100)
 glass(-190,-163,380,326,28,t);c.restore()
}
function confirm(t){
 studio(t)
 let ent=rise(t,13.48,14.13),pop=sm(t,14.96,15.6),exit=move(t,16.83,17.67)
 let X=wide?1360:523,Y=wide?530:1046,z=wide?2.16:2.13
 heading(t,13.47,15.17,'One last','look.',wide?146:cx,wide?473:335,wide?122:148,cream,'#ffc890',wide?'left':'center')
 heading(t,15.06,17.51,'Both posts','scheduled.',wide?128:cx,wide?473:335,wide?117:139,cream,'#ffbd87',wide?'left':'center')
 c.save();c.translate(X,Y+(1-ent)*H*1.1+exit*H);c.rotate((1-ent)*.095-.035*pop+exit*.22)
 c.scale(z,z)
 c.save();c.scale(1-.025*exp(-(((t-15)/.08)**2)),1-.025*exp(-(((t-15)/.08)**2)))
 let sy=mix(206,166,pop)
 shadow(-190,-sy,380,sy*2,24)
 rect(-191,-sy-1,382,sy*2+2,grad(-190,-sy,190,sy,['#7a727a','#24212c','#a3918e']),24)
 rect(-190,-sy,380,sy*2,'#1c1f24',23)
 clip(-178,-sy+1,356,sy*2-2,18)
 opacity(1-sm(t,14.96,15.26),()=>c.drawImage(img('draft'),51,778,1068,1245,-178,-sy,356,415))
 opacity(sm(t,15.18,15.46),()=>c.drawImage(img('receipt'),-178,-sy,356,331))
 hit(t,15,113,154)
 c.restore()
 glass(-190,-sy,380,sy*2,23,t)
 c.restore()
}
function nightScene(t){
 c.save();c.translate(cx,cy);c.scale(H/1440,H/1440)
 landscape(t,1,1+.056*(1-sm(t,17,24)),28-(t-17)*7);c.restore()
 heading(t,17.45,20.74,'The evening','is yours.',cx,wide?321:500,wide?127:134,cream,'#ffbf8d')
 let u=rise(t,20.45,21.48)
 if(u>0){
  let z=wide?176:181
  opacity(u,()=>{logo(cx, (wide?343:529)+95*(1-u),z,cream,u)})
  let p=rise(t,20.96,21.95)
  opacity(p,()=>text('Social scheduling for creators.',cx,(wide?476:685)+32*(1-p),wide?46:51,cream,'D',470,-.035))
 }
}
function render(t){
 c.save();c.scale(1/div,1/div);c.imageSmoothingQuality='medium'
 if(t<6.85)world(t)
 else if(t<10.54)copycut(t)
 else if(t<13.48)roll(t)
 else if(t<17.02)confirm(t)
 else nightScene(t)
 // fold wipe on the cut into the night
 for(let [at,col] of [[6.85,'#ff9256'],[17.02,'#161327']]){
  if(abs(t-at)>.49)continue
  let p=sm(t,at-.45,at+.45),x=mix(-1.45*W,2.45*W,p)
  poly([[x-.94*W,0],[x+.9*W,0],[x+.59*W,H/2],[x+.9*W,H],[x-.94*W,H],[x-1.25*W,H/2]],grad(x-W,0,x+W,H,[col,at==17.02?'#464064':'#ffd8ac',col]))
  poly([[x-1.25*W,H/2],[x+.59*W,H/2],[x+.9*W,H],[x-.94*W,H]],'#47182f1e')
 }
 c.fillStyle=c.createPattern(grain,'repeat');c.fillRect(0,0,W,H)
 c.restore()
}

// Separate social thumbnail. Compose into the middle square for cropped grids.
function cover(){
 c.save();c.scale(1/div,1/div)
 rect(0,0,W,H,'#e7ddd1');c.save(); c.translate(cx,cy+(wide?150:0));c.scale(H/1440,H/1440)
 landscape(.65,.02,1,0);c.restore()
 if(wide){
  logo(348,148,80,ink)
  text('Clock out at six.',190,345,120,ink,'M',800,-.07,'left')
  text('Post at eight.',190,485,148,'#9a351c','I',400,-.05,'left')
 }else{
  logo(cx,293,103,ink)
  text('Clock out at six.',cx,527,121,ink,'M',800,-.07)
  text('Post at eight.',cx,686,153,'#9a351c','I',400,-.05)
 }
 c.save();c.translate(wide?1450:540,wide?548:1423);c.rotate(wide?.091:-.09)
 const zoom=wide?1.03:1.46
 c.scale(zoom,zoom);c.translate(0,-408)
 phone(5.89,()=>{
  c.drawImage(img('compose'),-195,0,390,844);rect(-176,131.2,352,295.6,'#181721',12)
  c.save();c.translate(0,279);clip(-148,-148,296,296)
  c.scale(296/1440,296/1440);landscape(5.46,1,1,0)
  c.restore()
 })
 c.restore()
 if(!wide){
  c.save();c.translate(cx,cy+38);c.scale(H/1440,H/1440)
  c.drawImage(ranges[6][0],-center,-344);c.restore()
  rect(0,1350,1080,570,grad(0,1350,0,1920,['#14102100','#14102116','#141021ed']))
 }
 c.fillStyle=c.createPattern(grain,'repeat');c.fillRect(0,0,W,H);c.restore()
}
