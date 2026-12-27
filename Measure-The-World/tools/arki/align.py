"""Finds where each cue of the known recording falls in a new recording of the same words (MFCC + time warping).
python align.py OLD.mp3 NEW.mp3 t t t ...   prints old time, new time, and the match quality around it."""
import sys,subprocess,numpy as np
from scipy.fftpack import dct
SR=16000;H=160
def load(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def feat(x):
    n=512;w=np.hanning(400);F=np.array([np.abs(np.fft.rfft(np.append(x[i:i+400]*w,np.zeros(n-400))))**2 for i in range(0,len(x)-400,H)])
    m=lambda f:2595*np.log10(1+f/700);iv=lambda q:700*(10**(q/2595)-1);e=iv(np.linspace(m(80),m(7600),42))/SR*n;B=np.zeros((40,n//2+1))
    for i in range(40):
        k=np.arange(n//2+1);B[i]=np.clip(np.minimum((k-e[i])/(e[i+1]-e[i]),(e[i+2]-k)/(e[i+2]-e[i+1])),0,None)
    L=np.log(F@B.T+1e-6);c=dct(L,axis=1,norm='ortho')[:,1:14];c=(c-c.mean(0))/c.std(0);en=np.log(F.sum(1)+1e-6);en=(en-en.mean())/en.std();return np.c_[c,3*en],F.sum(1)
def main():
    a,b=map(load,sys.argv[1:3]);T=list(map(float,sys.argv[3:]));A,_=feat(a);B,Eb=feat(b);n,m=len(A),len(B)
    D=np.sqrt(((A[:,None,::1]-B[None])**2).sum(2)) if n*m<6e7 else None
    C=np.full((n+1,m+1),np.inf);C[0,0]=0;P=np.zeros((n+1,m+1),np.uint8)
    # row by row; the horizontal step is solved with a running minimum
    for i in range(1,n+1):
        d=D[i-1];di=C[i-1,:-1];up=C[i-1,1:]+1.2;best=np.minimum(di,up);P[i,1:]=np.where(di<=up,1,2);row=np.empty(m);run=np.inf;pr=P[i]
        for j in range(m):
            v=best[j]
            if run+1.2<v:v=run+1.2;pr[j+1]=3
            run=v+d[j];row[j]=run
        C[i,1:]=row
    i,j=n,m;path=[]
    while i>0 and j>0:
        path.append((i-1,j-1));q=P[i,j];i,j=(i-1,j-1) if q==1 else (i-1,j) if q==2 else (i,j-1)
    path=np.array(path[::-1]);cost=np.array([D[p] for p in map(tuple,path)])
    rms=np.sqrt(np.convolve(b**2,np.ones(320)/320,'same'));q=lambda t:rms[int(np.clip(t*SR,0,len(b)-1))]
    print('mean match cost',round(cost.mean(),2))
    for t in T:
        k=np.argmin(np.abs(path[:,0]*H/SR-t));u=path[k,1]*H/SR;near=[v for v in np.arange(u-.35,u+.35,.01) if 0<=v<len(b)/SR];lo=min(map(q,near));s=[v for v in near if q(v)<max(lo*2,.004)];e=min(s,key=lambda v:abs(v-u));w=(path[:,0]*H/SR>t)&(path[:,0]*H/SR<t+1.5);print(f'{t:6.2f} -> {u:6.2f}  quiet {e:6.2f}  rms {q(e):.4f}  cost {cost[w].mean() if w.any() else 0:.2f}')
if __name__=='__main__':main()
