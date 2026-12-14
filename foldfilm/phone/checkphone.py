from playwright.sync_api import sync_playwright
from pathlib import Path
import base64
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium')
 p=b.new_page(**pw.devices['Pixel 5'],offline=True)
 for f in sorted(Path('.').glob('QFold-*.mp4')):
  p.evaluate("""async data=>{const v=document.createElement('video');document.body.append(v);v.playsInline=true;v.muted=true;v.width=350;v.src=URL.createObjectURL(await(await fetch(data)).blob());v.playbackRate=2.5;await v.play()}""",'data:video/mp4;base64,'+base64.b64encode(f.read_bytes()).decode())
 try:
  p.wait_for_function("Array.from(document.querySelectorAll('video')).every(v=>v.ended)",timeout=25000)
 finally:
  print(p.evaluate("Array.from(document.querySelectorAll('video'),v=>[v.ended,v.videoWidth,v.videoHeight,v.currentTime,v.duration,v.error?.message,v.getVideoPlaybackQuality().totalVideoFrames])"))
 b.close()
