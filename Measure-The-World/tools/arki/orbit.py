"""Fills in the camera move between the Cycles keyframes with optical flow, one picture per video frame.
python orbit.py KEYDIR FIRST1440 SECOND1440 OUTDIR PART PARTS   (a01.json gives the clock; same easing as orbU in a01.html)"""
import sys,os,json,numpy as np,cv2
kd,k0,k1,out,part,parts=*sys.argv[1:5],int(sys.argv[5]),int(sys.argv[6]);cv2.setNumThreads(1)
K=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/../render/a01.json'));T=K['dur']-K['reveal'];N=int(T*30)+2;os.makedirs(out,exist_ok=True)
def U(t):
    q=min(1,max(0,t/T));return q*q/.24/.94 if q<.12 else (q-.06)/.94
def load(p):
    a=cv2.imread(p,-1).astype(np.float32);a[...,:3]*=a[...,3:]/255;return a
def key(j,big):return load([k0,k1][j]) if big else load(f'{kd}/k-{j:04d}.png')
gray=lambda a:cv2.cvtColor(np.clip(a[...,:3]+(255-a[...,3:])*.45,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY)
M=len([f for f in os.listdir(kd) if f.startswith('k-')])-1;last=None
for i in range(N*part//parts,N*(part+1)//parts):
    p=min(M-1e-6,U(i/30)*M);j=int(p);a=p-j
    if j!=last:
        big=j==0;A,B=key(j,big),key(j+1,big);d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);d.setFinestScale(1);ga,gb=gray(A),gray(B);F,G=d.calc(ga,gb,None),d.calc(gb,ga,None);h,w=ga.shape;X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32));last=j
    f0=-(1-a)*a*F+a*a*G;f1=(1-a)**2*F-a*(1-a)*G
    W=lambda I,f:cv2.remap(I,X+f[...,0],Y+f[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
    r=np.clip((1-a)*W(A,f0)+a*W(B,f1),0,255) if a>1e-4 else A.copy()
    al=np.maximum(r[...,3:],1e-3);r[...,:3]=np.clip(r[...,:3]*255/al,0,255);cv2.imwrite(f'{out}/{i:04d}.webp',r.round().astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,96])
print(N,'frames in all')
