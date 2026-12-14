from pathlib import Path as P
s=P('../q3/art.js').read_text().replace('Schedule both','Save draft')
s=s[:s.index(' if(t<23.93)')].replace('if(t<20.7){','if(t<18){')
s=s[:s.index(' }else if(t<15.28)')]+''' }
}
'''+s[s.index('// Sprite 0'):]
s=s[:s.index('function result')]+s[s.index('function end'):]
s=s.replace('sm(t,11.6,11.98),()=>result(t)','sm(t,11.6,11.98),()=>review(t+6.5)')
s+=''' story(t)
}
'''
P('art.js').write_text(s)
s=P('../q3/make.py').read_text().replace("+P('art.js').read_text()", "+P('art.js').read_text()+P('story.js').read_text()").replace('27*fps','60*fps').replace('/tmp/creview','/tmp/longframes').replace('Off-at-Six','Creator-Day').replace('frame(4.65','frame(4.32').replace('width={\'proof\':360,\'frames\':360}',"width={'proof':360,'frames':360}")
s=s[:s.index('enumerate([')]+'enumerate([1,4.2,12.25,17.48,18.46,19.58,21.53,22.25,23.3,24.6,25.67,26.4,27.61,28.86,29.61,30.56,31.37,32.4,33.25,34.67,35.71,36.5,37.45,38.82,39.84,40.56,41.87,43.21,44.62,45.78,46.79,47.61,48.39,49.53,50.18,51.48,52.81,53.52,54.63,55.61,56.56,57.19,58.23,59.75]):'+s[s.index('\n    P(\'/tmp/longframes/%'):]
s=s.replace('def html(demo):','def html():').replace(' if not demo or p.stem.isnumeric()', '').replace("+(P('play.html').read_text() if demo else '')",'').replace('html(False)','html()')
s=s[:s.index(" if mode=='app'")]+s[s.index(' with sync_playwright()'):]
P('make.py').write_text(s)
