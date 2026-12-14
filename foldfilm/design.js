// The Night Shift · QFold. Layout uses master pixels in both aspect ratios.
const out=document.getElementById('out'),wide=W>H, cx=W/2,cy=H/2
out.width=W/div;out.height=H/div
let c=out.getContext('2d',{alpha:false,willReadFrequently:true})
const {sin,cos,pow,PI,abs,floor,sqrt,exp,min,max}=Math
const clamp=x=>max(0,min(x,1)), mix=(a,b,p)=>a+(b-a)*p,range=(t,a,b)=>clamp((t-a)/(b-a))
const ease=p=>p*p*(3-2*p),sm=(t,a,b)=>ease(range(t,a,b)), quart=p=>p<.5?8*p**4:1-8*(p-1)**4, move=(t,a,b)=>quart(range(t,a,b)),rise=(t,a,b)=>1-pow(1-range(t,a,b),4)
let seed;const rand=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296)
const canvas=(w,h)=>{let e=document.createElement('canvas'); e.width=w;e.height=h;return e}
function grad(x,y,X,Y,colors){let g=c.createLinearGradient(x,y,X,Y);colors.forEach((col,i)=>g.addColorStop(i/(colors.length-1),col));return g}
function rect(x,y,w,h,col,r=0){c.fillStyle=col;if(!r)c.fillRect(x,y,w,h);else{c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}}
function clip(x,y,w,h,r=0){c.beginPath();c.roundRect(x,y,w,h,r);c.clip()}
function glow(x,y,r,color,k=1){c.save();c.translate(x,y);c.scale(1,k);let g=c.createRadialGradient(0,0,0,0,0,r);g.addColorStop(0,color);g.addColorStop(1,color.slice(0,7)+'00');rect(-r,-r,2*r,2*r,g);c.restore()}
function opacity(a,f){if(a<=0)return;c.save();c.globalAlpha*=clamp(a);f();c.restore()}
function circle(x,y,r,col){c.beginPath();c.arc(x,y,r,0,2*PI);c.fillStyle=col;c.fill()}
function line(x,y,u,v,col,w){c.beginPath();c.moveTo(x,y);c.lineTo(u,v);c.strokeStyle=col;c.lineWidth=w;c.stroke()}
function poly(points,col){c.beginPath();for(let p of points)c.lineTo(...p);c.closePath();c.fillStyle=col;c.fill()}
const ink='#211a22',cream='#fff6e6',orange='#ff995e'
const img=id=>document.getElementById(id)
function text(s,x,y,size,col=cream,f='M',wt=760,track=-.055,align='center'){
 c.font=(f=='I'?'400':wt)+' '+size+'px '+f;c.letterSpacing=size*track+'px';c.textAlign=align;c.textBaseline='alphabetic';c.fillStyle=col;c.fillText(s,x,y)
}
function logo(x,y,h,col=cream,open=1){
 c.save();c.translate(x,y);c.scale(h/32,h/32);c.translate(-61,-16);
 c.save();c.translate(0,15*(1-open));poly([[2,16],[15,3],[30,3],[17,16],[30,29],[15,29]],'#ff723b');c.restore()
 c.save();c.translate(0,-14*(1-open));poly([[2,16],[15,16],[30,29],[15,29]],'#ffae74');c.restore()
 opacity(open,()=>text('QFold',35,27,33,col,'M',800,-.071,'left'))
 c.restore()
}
function reveal(s,x,y,z,col,italic,p,align='center'){
 if(p<=0)return
 c.save();clip(x-1200,y-z*1.1,2400,z*1.39)
 text(s,x,y+z*1.43*(1-p),z,col,italic?'I':'M',770,italic?-.047:-.07,align);c.restore()
}
function heading(t,a,b,l1,l2,x,y,z,f=cream,g='#ffb07a',align='center'){
 opacity(1-sm(t,b-.31,b),()=>{
 let yy=y-43*sm(t,b-.41,b)
 reveal(l1,x,yy,z,f,false,rise(t,a,a+.69),align)
 reveal(l2,x,yy+z*.98,z*1.12,g,true,rise(t,a+.11,a+.87),align)
 })
}
let grain
function setup(){
 seed=503;grain=canvas(240,240);let ctx=grain.getContext('2d'),d=ctx.createImageData(240,240)
 for(let i=0;i<d.data.length;i+=4){d.data[i]=d.data[i+1]=d.data[i+2]=rand()*255;d.data[i+3]=9}ctx.putImageData(d,0,0)
 buildMountain()
}
