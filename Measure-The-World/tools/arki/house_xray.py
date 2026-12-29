"""The last shot of the hollow blocks Reel: a slow turn around the finished house, twice from the same camera: finished (h) and with bare block walls (b). The page wipes between them.
python house_xray.py plan | python house_xray.py KEYDIR OUTDIR PART PARTS     writes h-0000.webp.. and b-0000.webp.., numbered by video frame from the reveal"""
import sys,os,json,math,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));K=json.load(open(HERE+'/../render/p03.json'));T0,T1=K['reveal'],K['dur'];X0,X1=K['xray'][0]-.1,K['xray'][1]+1.2
from house_to_room import proj,mix,cl
def cam(t):q=cl((t-T0)/(T1-T0));return(.46-.30*q,.25-.07*q,44,-.05,1.0,.3)
TH=[mix(T0,T1,i/9) for i in range(10)];TB=[mix(X0,X1,i/5) for i in range(6)]
if __name__=='__main__':
    if sys.argv[1]=='plan':
        for n,L in(('h',TH),('b',TB)):print(n,*[','.join(f'{v:.5f}' for v in cam(t)) for t in L])
        print('camera',json.dumps(dict(az=[.46,.16],el=[.25,.18])));sys.exit()
    import cv2;cv2.setNumThreads(1);kd,out,part,parts=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);os.makedirs(out,exist_ok=True);W,H=1080,1920;Y,X=np.mgrid[0:H,0:W].astype(np.float32)
    def key(n,j):a=cv2.imread(f'{kd}/{n}-{j:04d}.png',-1).astype(np.float32);a[...,:3]*=a[...,3:]/255;return a
    PL=[(-4,0,3),(4,0,3),(4,2.7,3),(-4,2.7,3)];last={}
    def shot(n,L,t):
        M=len(L)-1;p=cl((t-L[0])/(L[-1]-L[0]))*M;j=min(M-1,int(p));a=p-j
        if last.get('k')!=(n,j):last.update(k=(n,j),A=key(n,j),B=key(n,j+1))
        A,B=last['A'],last['B']
        if a<1e-3:return A
        if a>1-1e-3:return B
        c=np.float32([proj(cam(t),q,W,H) for q in PL]);w=lambda I,tk:cv2.warpPerspective(I,cv2.getPerspectiveTransform(np.float32([proj(cam(tk),q,W,H) for q in PL]),c),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT);A,B=w(A,L[j]),w(B,L[j+1])
        g=lambda a:cv2.cvtColor(np.clip(a[...,:3]+(255-a[...,3:4])*.45,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY);d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);d.setFinestScale(1);ga,gb=g(A),g(B);F,G=d.calc(ga,gb,None),d.calc(gb,ga,None)
        f0=-(1-a)*a*F+a*a*G;f1=(1-a)**2*F-a*(1-a)*G;v=lambda I,f:cv2.remap(I,X+f[...,0],Y+f[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT);return(1-a)*v(A,f0)+a*v(B,f1)
    N=int((T1-T0)*30)+2
    for i in range(N*part//parts,N*(part+1)//parts):
        t=T0+i/30
        for n,L in(('h',TH),('b',TB)):
            if n=='b' and not X0<=t<=X1:continue
            r=np.clip(shot(n,L,t),0,255);al=np.maximum(r[...,3:4],1e-3);cv2.imwrite(f'{out}/{n}-{i:04d}.webp',np.dstack([np.clip(r[...,:3]*255/al,0,255),r[...,3:4]]).round().astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,95])
    print(N,'frames in all')
