// One vertical scroll surface, with seeded ridgelines rendered once per size.
const story=document.getElementById('story')
if(story){
 const journey=story.querySelector('.journey'), scenes=[...journey.children]
 const reduce=matchMedia('(prefers-reduced-motion: reduce)')
 const chapters=story.querySelector('.chapters'), advance=story.querySelector('.advance')
 let current=0,seed=74,frame=0
 const rnd=()=>((seed=Math.imul(1664525,seed)+1013904223>>>0)/4294967296)
 const round=Math.round
 const limit=x=>Math.max(0,Math.min(1,x))
 const smooth=x=>limit(x)**2*(3-2*limit(x))
 const local=id=>story.querySelector(id)
 function forest(){
  const w=journey.clientWidth,h=journey.clientHeight
  if(!w||!h)return
  seed=74
  local('.stars').innerHTML=Array.from({length:220},()=>{
   const d=rnd()*1.8+.4
   return '<i data-point="'+[rnd()*100,rnd()*61,d].join(',')+'"></i>'
  }).join('')
  for(const star of local('.stars').children){
   const [x,y,d]=star.dataset.point.split(',')
   Object.assign(star.style,{left:x+'%',top:y+'%',height:d+'px',width:d+'px'})
  }
  const thin=w/h<.95
  const W=1200,H=1000
  const profiles=[
   [48,51,46,55,49,57,54,51,57,50,46,53,48],
   [43,49,55,60,55,64,61,58,51,40,47,38,45],
   [44,52,60,62,66,68,64,62,56,58,51,43,46],
   [52,58,60,66,71,72,68,65,61,60,55,52,45],
   [57,59,65,67,72,77,78,75,69,64,63,59,53],
   [58,65,72,74,79,83,85,83,76,71,68,66,57],
   [66,73,80,84,87,90,88,84,82,79,73,70,68]
  ]
  const colors=['#e79261','#c96749','#9e4c42','#733a3e','#492735','#251c2a','#10131c']
  let far='',near=''
  profiles.forEach((profile,n)=>{
   const heights=profile.map(v=>v*10+(thin&&n<4?65:0))
   const ridge=[]
   function rough(x,a,y,b,scale){
    if(y-x<3){ridge.push([x,round(a)]);return}
    const m=round((x+y)/2),k=(a+b)/2+(rnd()-.5)*scale
    rough(x,a,m,k,scale*.58);rough(m,k,y,b,scale*.58)
   }
   for(let i=0;i<12;i++)rough(i*100,heights[i],i*100+100,heights[i+1],n<3?52:26)
   ridge.push([W,heights[12]])
   const top=x=>ridge.find(pt=>pt[0]>=x)[1]
   let body='<path fill="'+colors[n]+'" d="M-300 '+heights[0]+'L'+ridge.map(pt=>pt.join(' ')).join(' ')+'H1500V1300H-300Z"/>'
   if(n<3){
    for(let i=0;i<ridge.length-18;i+=9){
     let [x,y]=ridge[i],edge=ridge.slice(i,i+13).map(p=>p.join(' ')).join(' ')
     body+='<path fill="'+(x>650?'#ffd387':'#482940')+'" opacity="'+(.03+rnd()*.15)+'" d="M'+edge+'L'+(x-28)+' '+(y+65)+' '+(x-10)+' '+(y+25)+'Z"/>'
    }
   }
   if(n>=3){
    let trees=''
    function pine(x,y,height){
     const size=height*(h/w)*1.2
     const point=(u,v)=>round(x+size*u)+' '+round(y-height+height*v)
     let pts=[]
     for(let a=0;a<9;a++){
      let t=.14+a*.091
      pts.push(point((.03+t*.15)*(.7+rnd()*.55),t+.06),point(.075*t,t-.018))
     }
     pts.push(point(.018,.84),point(.018,1.16),point(-.018,1.16),point(-.018,.84))
     for(let a=8;a>=0;a--){
      let t=.14+a*.091
      pts.push(point(-.075*t,t-.018),point(-(.03+t*.15)*(.7+rnd()*.55),t+.06))
     }
     trees+='M'+point(0,0)+'L'+pts.join(' ')+'Z'
    }
    for(let x=0;x<W;){
     let ht=(n===6?130:n===5?62:n===4?33:16)*(.28+rnd()*.78)
     if(n===6)ht*=.35+Math.pow(Math.abs(x/600-1),2)*1.2
     pine(x,top(x),ht)
     x+=Math.max(2,ht*h/w*.095)
    }
    if(n===6)for(const [x,ht] of [[54,365],[101,254],[167,180],[1061,187],[1120,334],[1197,403]])pine(x,top(x)+8,ht*(thin?.74:1))
    body+='<path fill="'+colors[n]+'" d="'+trees+'"/>'
   }
   const svg='<svg viewBox="0 0 1200 1000" preserveAspectRatio="none" aria-hidden="true">'+body+'</svg>'
   if(n===6)near=svg
   else far+=svg
  })
  local('#terrain').innerHTML=far
  local('#near').innerHTML=near
  story.querySelectorAll('#terrain svg,#near svg').forEach((svg,n)=>{
   svg.style.setProperty('--zoom',String(.025+n*.027))
   svg.style.setProperty('--shift',((n%2?1:-1)*(.4+n*.45))+'%')
  })
  render()
 }
 function go(i){journey.scrollTo({top:i*journey.clientHeight,behavior:reduce.matches?'instant':'smooth'})}
 scenes.forEach((scene,i)=>{
  let button=document.createElement('button')
  button.setAttribute('aria-label',scene.dataset.name)
  button.onclick=()=>go(i)
  chapters.append(button)
 })
 advance.onclick=()=>go((current+1)%scenes.length)
 function render(){
  frame=0
  if(!journey.clientHeight)return
  const step=journey.scrollTop/journey.clientHeight
  current=Math.min(scenes.length-1,Math.max(0,round(step)))
  let p=limit((reduce.matches?current:step)/(scenes.length-1))
  for(const [name,v] of Object.entries({p,dusk:smooth((p-.04)/.51),night:smooth((p-.42)/.47),sun:1-smooth((p-.45)/.2),end:smooth((p-.80)/.20)}))story.style.setProperty('--'+name,v)
  story.classList.toggle('late',p>.5)
  story.querySelector('output').textContent='0'+(current+1)+' / 06'
  advance.textContent=current===5?'Top ↑':current?'Next ↓':'Scroll ↓'
  ;[...chapters.children].forEach((b,i)=>i===current?b.setAttribute('aria-current','step'):b.removeAttribute('aria-current'))
 }
 journey.addEventListener('scroll',()=>{if(!frame)frame=requestAnimationFrame(render)},{passive:true})
 new ResizeObserver(forest).observe(journey)
 reduce.addEventListener('change',render)
 forest()
}
