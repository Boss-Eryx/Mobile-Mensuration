"""The turn around the finished house, one picture per video frame, with the outside walls repainted on the way.
python orbit_house.py KEYDIR OUTDIR PART PARTS CLOCK.json   KEYDIR holds k-0000.png.. (white walls) and m-0000.png.. (mask) from house.py
Frames between the Cycles pictures come from optical flow, as in orbit.py. CLOCK gives dur, reveal and paints: [[time, '#rrggbb'], ...]."""
import sys,os,json,numpy as np,cv2
def tint(rgb,m,c):
    """rgb 0..255 BGR as displayed, m 0..1, c '#rrggbb': the white paint takes colour c but keeps its own light and shade"""
    v=np.array([int(c[i:i+2],16) for i in(5,3,1)],np.float32)/255;return rgb*(1-m)+m*rgb*(v/.93)
if __name__=='__main__':
    kd,out,part,parts=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);cv2.setNumThreads(1)
    K=json.load(open(sys.argv[5]));T=K['dur']-K['reveal'];N=int(T*30)+2;os.makedirs(out,exist_ok=True);PA=K['paints']
    def U(t):
        q=min(1,max(0,t/T));return q*q/.24/.94 if q<.12 else (q-.06)/.94
    def key(j):
        a=cv2.imread(f'{kd}/k-{j:04d}.png',-1).astype(np.float32);a[...,:3]*=a[...,3:]/255;g=cv2.imread(f'{kd}/m-{j:04d}.png',-1);return np.dstack([a,g[...,1].astype(np.float32)*(g[...,3]/255.)])
    gray=lambda a:cv2.cvtColor(np.clip(a[...,:3]+(255-a[...,3:4])*.45,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY)
    M=len([f for f in os.listdir(kd) if f.startswith('k-')])-1;last=None
    for i in range(N*part//parts,N*(part+1)//parts):
        p=min(M-1e-6,U(i/30)*M);j=int(p);a=p-j
        if j!=last:
            A,B=key(j),key(j+1);d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);d.setFinestScale(1);ga,gb=gray(A),gray(B);F,G=d.calc(ga,gb,None),d.calc(gb,ga,None);h,w=ga.shape;X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32));last=j
        f0=-(1-a)*a*F+a*a*G;f1=(1-a)**2*F-a*(1-a)*G
        W=lambda I,f:np.dstack([cv2.remap(I[...,:3],X+f[...,0],Y+f[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT),cv2.remap(I[...,3:],X+f[...,0],Y+f[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)])
        r=np.clip((1-a)*W(A,f0)+a*W(B,f1),0,255) if a>1e-4 else A.copy();m=r[...,4:5]/255;t=K['reveal']+i/30
        # each new colour is rolled on from left to right in .7 s
        k=max(n for n,(s,_) in enumerate(PA) if s<=t or n==0);c=tint(r[...,:3],m,PA[k][1])
        if k and t-PA[k][0]<.7:
            q=(t-PA[k][0])/.7;q=q*q*(3-2*q);ed=w*(.04+.92*q);o=tint(r[...,:3],m,PA[k-1][1]);s=np.clip((ed-X)/10+.5,0,1)[...,None];c=o*(1-s)+c*s;c=c+m*np.clip(1-np.abs(X-ed)/7,0,1)[...,None]*np.array([46,200,255],np.float32)*.8
        al=np.maximum(r[...,3:4],1e-3);x=np.dstack([np.clip(c*255/al,0,255),r[...,3:4]]);cv2.imwrite(f'{out}/{i:04d}.webp',x.round().astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,95])
    print(N,'frames in all')
