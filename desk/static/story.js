const story=document.querySelector('#story')
if(story){
 const slider=story.querySelector('#scrub'),toggle=story.querySelector('#motion')
 const buttons=[...story.querySelectorAll('.chapters button')]
 const lines=story.querySelectorAll('.line')
 const motion=matchMedia('(prefers-reduced-motion: reduce)')
 let position=0,target=0,running=false,frame,last,clips=[],startY,base
 function playback(on){
  running=on
  toggle.textContent=on?'Ⅱ':position>=300?'↻':'▶︎'
  toggle.setAttribute('aria-label',on?'Pause animation':position>=300?'Replay animation':'Play animation')
 }
 function paint(){
  const step=Math.round(position/100)
  for(const clip of clips)clip.currentTime=position*10
  buttons.forEach((b,i)=>{
   b.toggleAttribute('aria-current',i===step)
   if(i===step)b.setAttribute('aria-current','step')
   lines[i].setAttribute('aria-hidden',String(i!==step))
  })
  slider.value=Math.round(position)
  slider.style.setProperty('--fill',position/3+'%')
  slider.setAttribute('aria-valuetext',buttons[step].textContent)
  story.querySelector('#stepno').textContent='0'+(step+1)+' / 04'
 }
 function tick(t){
  frame=0
  const elapsed=last?Math.min(t-last,60):0
  last=t
  if(running)target=Math.min(300,target+elapsed/48)
  position+=motion.matches?target-position:(target-position)*(1-Math.exp(-elapsed/70))
  if(Math.abs(position-target)<.035)position=target
  if(position===300&&running)playback(false)
  paint()
  if(running||position!==target)frame=requestAnimationFrame(tick)
 }
 function resume(){
  if(!frame){last=0;frame=requestAnimationFrame(tick)}
 }
 function seek(p,direct=false){
  target=Math.max(0,Math.min(300,p))
  if(motion.matches||direct)position=target
  playback(false)
  paint()
  resume()
 }
 function sync(){
  cancelAnimationFrame(frame);frame=0
  if(document.body.dataset.tab!=='home')return
  clips=story.getAnimations({subtree:true}).filter(a=>a instanceof CSSAnimation)
  paint()
  playback(position===0&&!motion.matches)
  resume()
 }
 toggle.onclick=()=>{
  if(!running&&position>=300)position=target=0
  playback(!running);resume()
 }
 slider.oninput=()=>seek(+slider.value,true)
 buttons.forEach((b,i)=>b.onclick=()=>seek(i*100))
 story.addEventListener('wheel',e=>{
  if(e.ctrlKey||!e.deltaY)return
  e.preventDefault()
  seek(target+Math.max(-50,Math.min(50,e.deltaY*(e.deltaMode?8:.22))))
 },{passive:false})
 story.addEventListener('touchstart',e=>{
  if(e.touches.length!==1||e.target.closest('button,input,a')){startY=null;return}
  startY=e.touches[0].clientY;base=position
 },{passive:true})
 story.addEventListener('touchmove',e=>{
  if(startY!=null&&e.touches.length===1)seek(base+(startY-e.touches[0].clientY)*250/innerHeight,true)
 },{passive:true})
 story.addEventListener('touchend',()=>{if(startY!=null&&Math.abs(position-base)>1)seek(Math.round(position/100)*100);startY=null})
 motion.addEventListener('change',()=>seek(Math.round(position/100)*100,true))
 window.addEventListener('hashchange',sync)
 sync()
}
