import json,subprocess,numpy as np
from scipy.signal import fftconvolve
rd=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
v=rd('renders/finals/PRACTICAL-01-Floor-Tiles-ArkiBoy-v4.mp4');n=rd('episodes/PRACTICAL-01-Floor-Tiles/narration/full-ramon-v4.mp3');K=json.load(open('tools/render/a04.json'));C=json.load(open('episodes/PRACTICAL-01-Floor-Tiles/narration/full-ramon-v4-cuts.json'))
cp=[c for c in K['cp']];print(cp[:2],C[:2],len(cp),len(C));D=[]
for (txt,a,b) in C:
    q=n[int(a*16000):int(b*16000)];r=fftconvolve(v,q[::-1],'valid');t=np.argmax(r)/16000;near=min(cp,key=lambda c:abs(float(c[0])-t));D.append((round(float(near[0])-t,3),txt[:22]))
print('largest gap between voice and caption, s:',max(D,key=lambda d:abs(d[0])));print(sorted(D,key=lambda d:-abs(d[0]))[:5])
