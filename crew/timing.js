let shortCut=false
function render(t){
 let start=shortCut?19.95:24.6,finish=shortCut?23.70:28.65
 function earlier(q){
  if(shortCut){baseline(min(q,20.66));return}
  // inverse mapping from the edit to the scene clock
  if(q<13.5)baseline(q)
  else if(q<17.1)baseline(13.5+(q-13.5)*1.25)
  else if(q<20.7)baseline(18+(q-17.1)*4.62/3.6)
  else baseline(min(28.372,22.62+(q-20.7)*5.76/3.9))
 }
 function later(q){
  if(shortCut){baseline(q-3);return}
  baseline(q<30.16?28.38+(q-28.65)*1.78/1.51:q)
 }
 if(t<start){earlier(t);return}
 if(t>=finish+.56){later(t);return}
 let k=cv.width/1080;c.setTransform(k,0,0,k,0,0);c.lineCap=c.lineJoin='round';c.imageSmoothingQuality='high'
 if(t>=finish){crewScene(t-start);iris(X,Y,sm(t,finish,finish+.54),()=>shortCut?evening(t-3):agent(28.38+(t-28.65)*1.78/1.51));return}
 if(t<start+.43){
  earlier(t)
  iris(534,934,sm(t,start,start+.43),()=>crewScene(t-start))
 }else crewScene(t-start)
}
