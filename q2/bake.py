import subprocess as sp,os,sys
from PIL import Image
from io import BytesIO
os.makedirs('stills',exist_ok=True)
sp.run(['g++','-O3','-ffast-math','form.cpp','-o','/tmp/form'],check=True)
def make(i,p,f,w):
 raw=sp.check_output(['/tmp/form',str(i),str(p),str(w*2)])
 Image.open(BytesIO(raw)).resize((w,w),Image.Resampling.LANCZOS).save('stills/'+f+'.jpg',quality=96,subsampling=0)
for i in range(3):make(i,0,str(i),960)
if 'full' in sys.argv:
 for i in range(45):make(0,-1.7*(1-i/45)**2,'r%d'%i,1260 if i<16 else 880)
