from pathlib import Path as P
from playwright.sync_api import sync_playwright
import base64,sys,os,subprocess as sp,shutil,time
os.chdir(P(__file__).resolve().parent)
def data(x):return base64.b64encode(x.read_bytes()).decode()
def html(demo):
 css=''.join('@font-face{font-family:'+k+';font-weight:100 1000;src:url(data:font/woff2;base64,'+data(P('assets/'+f+'.woff2'))+')}' for k,f in [('M','manrope'),('D','dm-sans')])
 pics=''.join(f'<img id="pic{p.stem}" src="data:image/png;base64,{data(p)}">' for p in sorted(P('stills').glob('*.png')) if not demo or p.stem.isnumeric())
 return '''<!doctype html><html><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Off at six • QFold</title><style>body{margin:0}'''+css+'''</style></head><body><div hidden>'''+pics+'''</div><canvas></canvas><script>
 const images=Object.fromEntries([...document.images].map(el=>[el.id.slice(3),el]))
 const loaded=Promise.all([...document.images].map(i=>i.decode()).concat([document.fonts.load("800 40px M"),document.fonts.load("600 40px D")]))
 '''+P('art.js').read_text()+'</script>'+(P('play.html').read_text() if demo else '')+'</body></html>'
def build(mode):
 if mode=='app':
  P('QFold-Try.html').write_text(html(True));return
 with sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--disable-gpu','--disable-dev-shm-usage'])
  page=browser.new_page(offline=True)
  page.on('pageerror',lambda e:print(e,flush=True))
  page.set_content(html(False))
  width={'proof':360,'frames':360}.get(mode,1080)
  page.evaluate('w=>{cv.width=w;cv.height=w*16/9;return loaded.then(()=>true)}',width)
  def frame(t,kind="jpeg"):
   return base64.b64decode(page.evaluate("""([t,kind])=>{render(t);return cv.toDataURL('image/'+kind,.975).split(',')[1]}""",[t,kind]))
  if mode=='frames':
   P('/tmp/creview').mkdir(exist_ok=True)
   for i,t in enumerate([0,.48,1.1,1.66,2.15,2.55,2.93,3.4,4.7,5.73,6.55,7.34,8.53,9.52,10.56,11.85,13.04,13.72,14.79,16,17.44,18.13,19.95,20.86,21.37,22.55,23.6,24.51,25.79,26.9]):
    P('/tmp/creview/%02d.jpg'%i).write_bytes(frame(t))
  elif mode=='cover': P('QFold-Off-at-Six.png').write_bytes(frame(4.65,'png'))
  else:
   fps=15 if mode=='proof' else 30
   cmd=f'ffmpeg -loglevel error -y -threads 1 -f image2pipe -framerate {fps} -vcodec mjpeg -i - -vf scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p -vcodec libx264 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -crf 16 -threads 2 -preset veryfast {mode}.mp4'
   start=time.time()
   with sp.Popen(cmd.split(),stdin=sp.PIPE) as enc:
    for n in range(27*fps):
     if n%fps==0: print(n//fps,'s',round(time.time()-start),flush=True)
     enc.stdin.write(frame(n/fps))
    enc.stdin.close()
    if enc.wait():raise RuntimeError('encode failed')
  browser.close()
for arg in sys.argv[1:]:build(arg)
