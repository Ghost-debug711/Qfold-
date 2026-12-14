document.querySelector('#dismiss')?.addEventListener('click',e=>e.target.parentNode.remove())
for (const check of document.querySelectorAll('[name=to]')){
 const area=document.getElementById(check.value), text=area.querySelector('textarea')
 function update(){
  area.hidden=!check.checked
  const length=['threads','x'].includes(check.value)?new TextEncoder().encode(text.value).length:[...text.value].length
  const max={ig:2200,threads:500,x:280,tt:2200}[check.value]
  const counter=area.querySelector('output')
  counter.textContent=length+' / '+max
  counter.classList.toggle('over',length>max)
 }
 check.onchange=text.oninput=update
 update()
}
const fileInput=document.querySelector('[type=file]')
if(fileInput){
 const preview=document.querySelector('#preview'), tools=document.querySelector('#tools')
 let objectUrl
 function render(file){
  if(objectUrl) URL.revokeObjectURL(objectUrl)
  if(file){
   const node=document.createElement(/\.mp4$/i.test(file.name)?'video':'img')
   objectUrl=URL.createObjectURL(file)
   node.src=objectUrl
   node.alt='Post preview'
   node.controls=node.playsInline=true
   preview.querySelector('video,img')?.remove()
   preview.append(node)
  }
  tools.hidden=!preview.querySelector('video,img')
  tools.querySelector('span').textContent=file?.name||'Saved media'
 }
 render()
 fileInput.onchange=()=>{if(fileInput.files.length)render(fileInput.files[0])}
 document.querySelector('#clear').onclick=()=>{
  preview.querySelector('video,img')?.remove()
  const remove=preview.querySelector('input')
  if(remove)remove.checked=true
  fileInput.value=''
  render()
 }
 document.querySelector('#replace').onclick=()=>fileInput.click()
 const clock=new Intl.DateTimeFormat('en-GB',{timeZone:'Africa/Lagos',hour:'2-digit',minute:'2-digit'})
 const showTime=()=>document.querySelector('#clock').textContent='Lagos · '+clock.format(new Date())
 showTime()
 setInterval(showTime,10000)
 const sections=[...document.querySelectorAll('main section')]
 function active(){
  let current=sections.filter(s=>s.getBoundingClientRect().top<innerHeight*.35).pop()||sections[0]
  if(innerWidth>950)current=document.querySelector(location.hash==='#queue'||location.hash.startsWith('#post')?'#queue':'#composer')
  if(innerHeight+scrollY>=document.documentElement.scrollHeight-2)current=sections.at(-1)
  document.querySelectorAll('nav a').forEach(a=>{
   if(a.hash==='#'+current.id)a.setAttribute('aria-current','location')
   else a.removeAttribute('aria-current')
  })
 }
 active()
 window.addEventListener('hashchange',active)
 window.addEventListener('scroll',active,{passive:true})
}
document.addEventListener('click',async e=>{
 const button=e.target.closest('.copy')
 if(!button)return
 try{
  await navigator.clipboard.writeText(button.parentNode.querySelector('p').textContent)
  button.textContent='Copied'
 }catch{button.textContent='Select caption to copy'}
})
// Only refresh status markup. Never replace a composer or a handoff being edited.
const queue=document.querySelector('#queue')
if(queue)setInterval(async()=>{
 if(document.hidden||queue.contains(document.activeElement)||queue.querySelector('details[open]')||queue.querySelector('[name=link]'))return
 try{
  const response=await fetch('/')
  if(response.redirected||!response.ok)return
  const updated=new DOMParser().parseFromString(await response.text(),'text/html').querySelector('#queue')
  if(updated&&!queue.contains(document.activeElement)&&!queue.querySelector('details[open]'))queue.replaceChildren(...updated.childNodes)
 }catch{}
},12000)
