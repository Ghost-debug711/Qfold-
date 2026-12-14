from pathlib import Path as P
from playwright.sync_api import sync_playwright
import base64,sys,os,subprocess as sp,shutil,time
os.chdir(P(__file__).resolve().parent)
def data(x):return base64.b64encode(x.read_bytes()).decode()
def html(short=False):
 css=''.join('@font-face{font-family:'+k+';font-weight:100 1000;src:url(data:font/woff2;base64,'+data(P('assets/'+f+'.woff2'))+')}' for k,f in [('M','manrope'),('D','dm-sans')])
 pics=''.join(f'<img id="pic{p.stem}" src="data:image/png;base64,{data(p)}">' for p in sorted(P('stills').glob('*.png')))
 return '''<!doctype html><html><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Off at six • QFold</title><style>body{margin:0}'''+css+'''</style></head><body><div hidden>'''+pics+'''</div><canvas></canvas><script>
 const images=Object.fromEntries([...document.images].map(el=>[el.id.slice(3),el]))
 const loaded=Promise.all([...document.images].map(i=>i.decode()).concat([document.fonts.load("800 40px M"),document.fonts.load("600 40px D")]))
 '''+(P('short-art.js').read_text() if short else P('art.js').read_text()+P('story.js').read_text())+P('bots.js').read_text()+P('timing.js').read_text()+'</script>'+'</body></html>'
def build(mode):
 with sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--disable-gpu','--disable-dev-shm-usage'])
  page=browser.new_page(offline=True)
  page.on('pageerror',lambda e:print(e,flush=True))
  short=mode.endswith('30')
  page.set_content(html(short))
  page.evaluate('x=>shortCut=x',short)
  mode=mode.rstrip('036')
  width={'proof':360,'frames':360}.get(mode,1080)
  page.evaluate('w=>{cv.width=w;cv.height=w*16/9;return loaded.then(()=>true)}',width)
  def frame(t,kind="jpeg"):
   return base64.b64decode(page.evaluate("""([t,kind])=>{render(t);return cv.toDataURL('image/'+kind,.975).split(',')[1]}""",[t,kind]))
  if mode=='frames':
   P('/tmp/crewframes').mkdir(exist_ok=True)
   for i,t in enumerate(([19.7,20.45,21.23,22.33,23.24,24.12,25.78,27.25,29.36] if short else [12.1,16.55,18.24,19.9,21.53,23.1,24.88,25.66,26.1,26.71,27.5,28.57,29.9,34.4,37.8,41.56,45.36,48.93,51.11,54.89,58.77])):
    P('/tmp/crewframes/%s-%02d.jpg'%('s' if short else 'l',i)).write_bytes(frame(t))
  elif mode=='cover': P('QFold-Alert-Crew.png').write_bytes(frame(27.7,'png'))
  else:
   fps=15 if mode=='proof' else 30
   cmd=f'ffmpeg -loglevel error -y -threads 1 -f image2pipe -framerate {fps} -vcodec mjpeg -i - -vf scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p -vcodec libx264 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -crf 16 -threads 2 -preset veryfast {mode}{30 if short else 60}.mp4'
   start=time.time()
   with sp.Popen(cmd.split(),stdin=sp.PIPE) as enc:
    for n in range((30 if short else 60)*fps):
     if n%fps==0: print(n//fps,'s',round(time.time()-start),flush=True)
     enc.stdin.write(frame(n/fps))
    enc.stdin.close()
    if enc.wait():raise RuntimeError('encode failed')
  browser.close()
for arg in sys.argv[1:]:build(arg)
