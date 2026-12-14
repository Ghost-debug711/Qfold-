from pathlib import Path as P
def src(k):return P('../extended/'+k).read_text()
for key in ['art.js','short-art.js']:
 s=src(key).replace('function render(t){','function baseline(t){')
 a=s.index('function evening(')
 b=s.index('function baseline(',a)
 s=s[:b].rstrip()[:-1]+' deliveryBadge(t)\n}\n'+s[b:]
 P(key).write_text(s)
s=src('story.js')
s=s.replace("label('Reel #13',355,1394,64,ink,725)","label('Reel #13',355,1394,64,ink,725);bot(1,869,1356,115,t)")
s=s.replace("network(0,191,725,86)","bot(0,191,719,147,t);network(0,250,761,56)").replace("label('Instagram',266,741,52,ink,675)","label('Pip',303,742,57,ink,730)").replace("label('Comments',610,740,44,muted)","label('New comment',502,740,46,muted)")
s=s.replace("network(0,-324,0,108);label('Instagram Reel',-230,-6,57,ink,692)","bot(2,-322,0,164,t);network(0,-256,53,69);label('Instagram Reel',-179,-6,54,ink,692)").replace("label('Posted at 10 AM',-230,67,49","label('Posted at 10 AM',-179,67,47")
s=s.replace("headline('Post it yourself',323,113,start,milk)","headline('Get a reminder.',295,112,start,milk)").replace("headline('on TikTok.',449,120,out(t,49.79,50.46),milk)","headline('Post in TikTok.',432,113,out(t,49.79,50.46),milk)").replace('tik(199,718,116)','bot(1,197,703,150,t);tik(252,771,64)').replace("label('10:15 AM  ·  Lagos',293,779,47","label('Orbit  ·  10:15 AM Lagos',302,779,45")
s=s.replace("'Ready to post in TikTok',293,705,55","'Ready to post in TikTok',302,705,54")
P('story.js').write_text(s)
s=src('make.py').replace("+'</script>'", "+P('bots.js').read_text()+P('timing.js').read_text()+'</script>'")
s=s.replace("page.set_content(html(mode=='original'))","short=mode.endswith('30')\n  page.set_content(html(short))\n  page.evaluate('x=>shortCut=x',short)\n  mode=mode.rstrip('036')").replace('27 if mode==\'original\' else 60','30 if short else 60').replace('{mode}.mp4','{mode}{30 if short else 60}.mp4')
s=s.replace('/tmp/longframes','/tmp/crewframes')
s=s[:s.index('enumerate([')]+'''enumerate(([19.7,20.45,21.23,22.33,23.24,24.12,25.78,27.25,29.36] if short else [12.1,16.55,18.24,19.9,21.53,23.1,24.88,25.66,26.1,26.71,27.5,28.57,29.9,34.4,37.8,41.56,45.36,48.93,51.11,54.89,58.77])):'''+s[s.index('\n    P(\'/tmp/crewframes/%'):]
s=s.replace("P('/tmp/crewframes/%02d.jpg'%i)","P('/tmp/crewframes/%s-%02d.jpg'%('s' if short else 'l',i))").replace("frame(4.32,'png')","frame(27.7,'png')").replace('QFold-Creator-Day.png','QFold-Alert-Crew.png')
P('make.py').write_text(s)
