import subprocess as sp,numpy as np
for path in ['SG-LABZ.mp4','review.mp4']:
 sp.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,r_frame_rate,duration,nb_frames,channels',path],check=True)
 def raw(args):
  return sp.check_output(['ffmpeg','-v','error','-xerror','-i',path]+args.split()+['-'])
 frames=np.frombuffer(raw('-vf scale=180:320 -pix_fmt gray -f rawvideo'),np.uint8).reshape(600,320,180)
 audio=np.frombuffer(raw('-ac 1 -ar 48000 -af highpass=f=1800 -f f32le'),np.float32)
 for f in (22,336,456):
  start=1600*f-4800
  env=np.mean(audio[start:start+9600].reshape(-1,48)**2,axis=1)
  print('contact',f,'transient offset in ms',env.argmax()-100,'motion before and after',np.abs(np.diff(frames[f-4:f+4].astype(float),axis=0)).mean((1,2)).round(2))
