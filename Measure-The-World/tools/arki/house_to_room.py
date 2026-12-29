"""The last shot of the tiles Reel: a short turn around the finished house, in through the bedroom window, then a slow turn around the tiled 4 x 3 m room.
python house_to_room.py plan                 prints the three camera lists for house.py and room.py
python house_to_room.py KEYDIR OUTDIR PART PARTS   KEYDIR holds o-0000.png.. (house), p-0000.png.. (going in) and r-0000.png.. (room)
Pictures between the Cycles pictures: the wall with the window is lined up exactly from the camera, optical flow does the rest."""
import sys,os,json,math,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));K=json.load(open(HERE+'/../render/a04.json'));T0,(P0,P1),T1=K['reveal'],K['push'],K['dur'];R0=P1-.40
cl=lambda v:min(1,max(0,v));ss=lambda v:(lambda q:q*q*q*(q*(6*q-15)+10))(cl(v));mix=lambda a,b,k:a+(b-a)*k
WIN=(2.0,1.48,3.0);NO,NP,NR=5,25,8          # number of pictures in each part
def house(t):
    e=ss((t-P0)/(P1-P0));d=(t-T0)/(P1-T0);R=44*math.exp(math.log(3.4/44)*e);k=(1-e)*R/44;s=(-.05,1.0,.3)
    return(mix(.42-.16*d,0,e),mix(.24-.03*d,.02,e),R,*[w+(a-w)*k for w,a in zip(WIN,s)])
def room(t):q=cl((t-R0)/(T1-R0));return(.55-.25*q,.62-.08*q,18.9,0,.95,0)
TO=[mix(T0,P0,i/(NO-1)) for i in range(NO)];TP=[mix(P0,P1,i/(NP-1)) for i in range(NP)];TR=[mix(R0,T1,i/(NR-1)) for i in range(NR)]
def proj(c,p,W,H):
    az,el,R,tx,ty,tz=c;s,k,a,b=math.sin(az),math.cos(az),math.sin(el),math.cos(el);f=(s*b,a,k*b);r=(k,0,-s);u=(-s*a,b,-k*a);d=[p[i]-(tx,ty,tz)[i]-f[i]*R for i in range(3)];q=H/2/math.tan(math.radians(16))/-sum(x*y for x,y in zip(d,f));return[W/2+q*sum(x*y for x,y in zip(d,r)),H/2-q*sum(x*y for x,y in zip(d,u))]
if __name__=='__main__':
    if sys.argv[1]=='plan':
        for n,f,L in(('o',house,TO),('p',house,TP),('r',room,TR)):print(n,*[','.join(f'{v:.5f}' for v in f(t)) for t in L])
        sys.exit()
    import cv2;cv2.setNumThreads(1);kd,out,part,parts=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);os.makedirs(out,exist_ok=True);W,H=1080,1920;Y,X=np.mgrid[0:H,0:W].astype(np.float32);memo={}
    def key(n,j):
        if (n,j) not in memo:
            a=cv2.imread(f'{kd}/{n}-{j:04d}.png',-1).astype(np.float32);a[...,:3]*=a[...,3:]/255;memo[n,j]=a if a.shape[1]==W else cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC)
            for q in[q for q in memo if q[0]!=n or q[1]<j-1]:memo.pop(q)
        return memo[n,j]
    PL=[(1,.9,3),(3,.9,3),(3,2.1,3),(1,2.1,3)]
    def shot(n,cam,L,t):
        M=len(L)-1;p=cl((t-L[0])/(L[-1]-L[0]))*M;j=min(M-1,int(p));a=p-j;A,B=key(n,j),key(n,j+1)
        if a<1e-3:return A.copy()
        if a>1-1e-3:return B.copy()
        if n!='r':
            c=np.float32([proj(cam(t),q,W,H) for q in PL]);w=lambda I,tk:cv2.warpPerspective(I,cv2.getPerspectiveTransform(np.float32([proj(cam(tk),q,W,H) for q in PL]),c),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT);A,B=w(A,L[j]),w(B,L[j+1])
        g=lambda a:cv2.cvtColor(np.clip(a[...,:3]+(255-a[...,3:4])*.45,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY);d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);d.setFinestScale(1);ga,gb=g(A),g(B);F,G=d.calc(ga,gb,None),d.calc(gb,ga,None)
        f0=-(1-a)*a*F+a*a*G;f1=(1-a)**2*F-a*(1-a)*G;v=lambda I,f:cv2.remap(I,X+f[...,0],Y+f[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT);return(1-a)*v(A,f0)+a*v(B,f1)
    N=int((T1-T0)*30)+2
    for i in range(N*part//parts,N*(part+1)//parts):
        t=T0+i/30;r=shot('o',house,TO,t) if t<P0 else shot('p',house,TP,t) if t<P1 else None
        if t>R0:
            q=ss((t-R0)/(P1-R0));m=shot('r',room,TR,t);z=1.16-.16*(1-(1-cl((t-R0)/1.1))**3);m=cv2.warpAffine(m,np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC);r=m if r is None else r*(1-q)+m*q
        r=np.clip(r,0,255);al=np.maximum(r[...,3:4],1e-3);x=np.dstack([np.clip(r[...,:3]*255/al,0,255),r[...,3:4]]);cv2.imwrite(f'{out}/{i:04d}.webp',x.round().astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,95])
    print(N,'frames in all')
