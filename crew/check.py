"""Check all media streams and spot-check the three alert onsets against the edit."""
import json,sys,hashlib,subprocess as sp
import numpy as np
from pathlib import Path
for p in sorted(Path('.').glob('QFold-Crew-'+sys.argv[1]+'*.mp4')):
 info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',p]))
 v,a=info['streams'];duration=int(sys.argv[1])
 assert (v['width'],v['height'])==((720,1280) if 'Android' in p.name else (1080,1920))
 assert (v['codec_name'],v['r_frame_rate'],int(v['nb_frames']))==('h264','30/1',duration*30)
 assert (a['codec_name'],a['channels'])==('aac',2)
 assert abs(float(v['duration'])-duration)<.001 and abs(float(a['duration'])-duration)<.001
 data=p.read_bytes();assert data.index(b'moov')<data.index(b'mdat')
 print(p,hashlib.md5(data).hexdigest(),v['width'],v['height'],v['nb_frames'],'frames',a['sample_rate'],'Hz')
 start=19.95 if duration==30 else 24.60
 signal=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',p,'-vn','-ac','1','-ar','48000','-f','f32le','-']),dtype='<f4')
 assert np.all(np.isfinite(signal))
 for i,m in enumerate(['Pip','Orbit','Bloom']):
  cue=start+.86+.57*i
  k=round(cue*48000);section=signal[k:k+9600]
  level=10*np.log10(np.mean(section**2))
  print(m,round(cue,3),round(float(level),1),'dBFS')
  assert level>-35
