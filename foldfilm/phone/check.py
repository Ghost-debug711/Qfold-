from pathlib import Path
import subprocess,json
from PIL import Image
for f in Path('.').glob('*.mp4'):
 data=f.read_bytes()
 assert 0<data.find(b'moov')<data.find(b'mdat')
 d=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))['streams']
 v,a=d
 assert a['duration']==v['duration'] and v['codec_name']=='h264' and a['codec_name']=='aac' and a['profile']=='LC' and v['profile']=='Constrained Baseline'
 subprocess.run(['ffmpeg','-v','error','-xerror','-threads','2','-i',f,'-f','null','-'],check=True)
 print(f,v['duration'],len(data),flush=True)
im=Image.open('QFold-preview.gif');print(im.n_frames,im.size,im.info['duration'],im.info['loop'])
for i in range(im.n_frames):im.seek(i);im.load()
