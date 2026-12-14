document.querySelector('#dismiss')?.addEventListener('click',e=>e.target.parentNode.remove())
for (const check of document.querySelectorAll('[name=to]')){
 const area=document.getElementById(check.value), text=area.querySelector('textarea')
 function update(){
  area.hidden=!check.checked
  const length=['threads','x'].includes(check.value)?new TextEncoder().encode(text.value).length:[...text.value].length
  area.querySelector('output').textContent=length+' / '+({ig:2200,threads:500,x:280,tt:2200})[check.value]
 }
 check.onchange=text.oninput=update
 update()
}
document.querySelector('[type=file]')?.addEventListener('change',e=>{
 const file=e.target.files[0]
 if(!file)return
 const node=document.createElement(file.type.startsWith('video')?'video':'img')
 node.src=URL.createObjectURL(file)
 node.controls=node.playsInline=true
 document.querySelector('#preview').replaceChildren(node)
})
for(const button of document.querySelectorAll('.copy'))button.onclick=async()=>{
 await navigator.clipboard.writeText(button.parentNode.querySelector('p').textContent)
 button.textContent='Copied'
}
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
