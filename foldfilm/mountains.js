// Original procedural matte paintings. View coordinates are 1440 units high.
let ranges=[],stars,clouds,skyplate
const base=1060, span=2980, center=span/2
function pine(x,y,h,col){
 let w=h*(.07+rand()*.1),n=h>75?31:h>30?14:6,lean=h*(rand()-.5)*.049
 rect(x-h*.009,y-h*.93,h*.018,h*.96,col)
 c.beginPath()
 c.moveTo(x+lean,y-h)
 for(let sign of [-1,1]){
  for(let i=0;i<n;i++){
   let k=(sign==-1?i+1:n-i)/n,z=y-h+k*h*.88
   let a=x+(1-k)*lean,r=sign*w*(.69+.41*rand())*k**.8
   c.lineTo(a+r*.35,z-h*.054);c.lineTo(a+r*.75,z-h*.018)
   c.lineTo(a+r,z+h*.017*rand());c.lineTo(a+r*.61,z-h*.004)
   c.lineTo(a+r*.76,z+h*.018);c.lineTo(a+r*.35,z+h*.012)
  }
  c.lineTo(x,sign==-1?y-.14*h:y-h)
 }
 c.fillStyle=col;c.fill()
}
function buildMountain(){
 let main=c
 skyplate=canvas(2560,1440)
 seed=1411;stars=canvas(3000,1100);c=stars.getContext('2d')
 for(let i=0;i<3000;i++){
  let x=rand()*3000,y=rand()*1060,r=rand()**6*1.42+.31
  opacity(.25+.75*rand(),()=>{circle(x,y,r,'#fffaec');if(r>1.37)glow(x,y,7,'#aeaaff66')})
 }
 seed=774;clouds=canvas(3000,1000);c=clouds.getContext('2d')
 for(let i=0;i<140;i++){let x=rand()*3000,y=200+rand()*670,r=rand()*400+48
  c.save();c.translate(x,y);c.rotate(-.05);glow(0,0,r,i%4?'#fff7e240':'#90465522',.014+rand()*.08);c.restore()}
 const day=['#e79468','#da745d','#a65050','#713554','#442440','#29192f','#171424']
 const late=['#666596','#474d7a','#343c6e','#212850','#151d3c','#0f142d','#090f20']
 const land=[
 [721,566,660,534,651,600,669,775,702,783,822,757,698,590,652,510,632,574,668],
 [582,527,743,622,562,695,607,693,825,890,819,794,699,744,667,580,711,613,650],
 [700,766,619,745,678,702,767,815,874,950,869,833,770,695,711,806,668,737,636],
 [702,651,691,657,744,808,849,867,925,972,1003,918,883,777,705,774,749,739,656],
 [709,808,821,784,851,834,898,954,988,1044,999,960,905,896,843,850,772,784,735],
 [809,613,809,869,957,949,966,1020,1088,1114,1043,990,970,951,981,909,885,827,680],
 [900,912,975,980,993,1020,1118,1195,1490,1600,1580,1226,1160,1045,891,953,929,856,731]]
 for(let i=0;i<land.length;i++){
  let ys=new Float32Array(span+1),v=land[i]
  seed=330+i
  function ridge(l,r,u,z,k){if(r-l<=1){ys[l]=u;ys[r]=z;return}
   let m=(l+r)>>1,y=(u+z)/2+k*(rand()-.5)
   ridge(l,m,u,y,k*.595);ridge(m,r,y,z,k*.595)}
  for(let j=0;j<v.length-1;j++)ridge(Math.round(j*span/18),Math.round((j+1)*span/18),v[j],v[j+1],i<3?103:34)
  let layer=[]
  for(let n=0;n<2;n++){
   let plate=canvas(span,1100),col=(n?late:day)[i];layer.push(plate)
   c=plate.getContext('2d');c.translate(0,-350);seed=443+i
   c.save();c.beginPath();c.moveTo(0,1500)
   for(let j=0;j<span;j++)c.lineTo(j,ys[j])
   c.lineTo(span,1500);c.closePath()
   c.fillStyle=i<5?grad(0,Math.min(...v)+60,0,base+65,[col,col,n?'#9d7192':'#ffb579']):col;c.fill();c.clip()
   if(i<=2){
    for(let j=0;j<span;j+=1+floor(rand()*10)){
     let h=10+rand()*(125-i*21),b=j+(j<center?1:-1)*h*.66
     let color=(j<center?ys[j+4]>ys[j]:ys[j+4]<ys[j])?(n?'#bcaaf31c':'#ffdaa320'):'#28143414'
     poly([[j-2,ys[j]-10],[j+5+rand()*23,ys[j]],[b,ys[j]+h],[mix(b,j,.48),ys[j]+h*.57]],color)
    }
   }
   c.restore()
   if(i>=3){
    for(let j=0;j<span;j+=i>=6?9:2){
     let h=(i==6?140:i===5?81:i==4?34:14)*(.14+rand()**2)
     pine(j,ys[j]+4,h,col)
    }
   }
   if(i==6){
    for(let s of [-1,1]){
     for(let j=0;j<11;j++){
      let x=center+s*((wide?658:360)+rand()*146)
      pine(x,1400,340+rand()*510,col)
     }
     for(let j=0;j<13;j++)pine(center+s*(1110+rand()*304),1190,280+rand()*595,col)
    }
   }
  }
  ranges.push(layer)
 }
 c=main
}
function landscape(t,night,lens=1,pan=0,high=false){
 const main=c
 c=skyplate.getContext('2d',{willReadFrequently:true})
 c.save();c.translate(1280,0)
 const sx=high?100:96-4*t,sy=high?730:666+25*t+169*night
 function sky(colors){rect(-1280,0,2560,1080,grad(0,0,0,965,colors))}
 sky(['#e7ddd1','#ffe9c9','#ffd19c','#ff9a63','#f76447'])
 opacity(night,()=>{
  sky(['#0b1026','#181e42','#383667','#925c7a','#ed8873'])
  c.drawImage(stars,-1500+5*t,-25)
 })
 opacity(.75-.57*night,()=>c.drawImage(clouds,-1500+t*6,20))
 opacity(1-night,()=>{glow(sx,sy,530,'#ffac5da0')
 glow(sx,sy,300,'#fff38196')
 circle(sx,sy,high?127:99,'#fffee0')})
 let moonX=wide?535:171,moonY=833-night*(wide?232:166)-1.4*t
 opacity(night,()=>{
  glow(moonX,moonY,220,'#ffcaba60');glow(moonX,moonY,83,'#fff8d96b')
  circle(moonX,moonY,46,'#fff5d9')
  seed=900;for(let i=0;i<24;i++){let a=rand()*6.28,r=rand()*38;circle(moonX+cos(a)*r,moonY+sin(a)*r,rand()*7,'#d3967821')}
 })
 for(let i=0;i<5;i++){
  let d=pan*(i+1)*.14
  c.drawImage(ranges[i][0],-center+d,350)
  opacity(night,()=>{c.drawImage(ranges[i][1],-center+d,350)})
  if(i<2)opacity(1-night,()=>glow(sx,sy+36,370,'#feb46663'))
 }
 opacity(1-sm(t,1.65,2.7),()=>{for(let j=0;j<5;j++){
  let x=-245+t*33+j*35,y=635+sin(j*3.4)*26-6*t
  if(t>16){x-=527;y+=10*t}
  c.beginPath();c.moveTo(x-11,y-sin(t*3+j)*3-3);c.quadraticCurveTo(x-6,y-4,x,y+2);c.quadraticCurveTo(x+3,y-5,x+11,y-4+sin(t*3+j)*3);c.strokeStyle=night>.68?'#171834':'#542c37';c.lineWidth=1.7;c.stroke()
 }})
 c.restore()
 // Ripples reflect the live mountain silhouette, sun, and moving sky.
 c.save();c.translate(0,2*base);c.scale(1,-1);c.drawImage(skyplate,0,680,2560,380,0,680,2560,380);c.restore()
 rect(0,base,2560,380,grad(0,base,0,1440,['#ffb89348','#1a10296b','#0b102cd8']))
 let xstar=1280+mix(sx,moonX,night)
 opacity(1-.7*night,()=>glow(xstar,base+30,232,'#ffb77a8a',1.48))
 seed=421
 for(let j=0;j<2600;j++){
  let y=rand()**1.52,x=rand()*2600,dx=sin(x*22+t*.87)*y*26
  rect(x+dx,base+360*y,3+rand()*82*y,rand()*1.81+.35,j%3?'#ffd5b033':'#10102d54')
 }
 for(let j=0;j<540;j++){
  let y=rand(),x=(rand()+rand()-1)*(23+y*152)
  opacity(.4+.36*sin(t*2.5+j),()=>rect(xstar+x+sin(t+j)*7,base+y*295,rand()*27+3,.6+rand()*2,'#ffe5a9'))
 }
 c.save();c.beginPath();c.rect(0,0,2560,base);c.clip()
 for(let i=5;i<6;i++){c.drawImage(ranges[i][0],1280-center+pan,350);opacity(night,()=>c.drawImage(ranges[i][1],1280-center+pan,350))}
 c.restore()
 opacity(night,()=>{
  seed=471
  for(let i=0;i<88;i++){
   let x=1280+(i%2?-1:1)*(200+rand()*922)+pan,y=base-5-rand()*12
   let size=rand()*1.6+.6
   glow(x,y,7*size,'#ff794c94')
   rect(x,y,size*1.9,size*1.5,'#ffdf96')
   rect(x,base+1,size,1+rand()*21,'#ffcd821f')
  }
 })
 c=main
 c.save();c.scale(lens,lens);c.drawImage(skyplate,-1280,-720)
 let shift=pan*1.37
 c.drawImage(ranges[6][0],-center+shift,-370)
 opacity(night,()=>c.drawImage(ranges[6][1],-center+shift,-370))
 c.restore()
}
