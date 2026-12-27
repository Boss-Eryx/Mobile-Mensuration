"""ARKI-BOY quiet background: drops of water in a large, dark space. Written here; players from sound_kit.py (Blender Motion Graphics Skill, MIT).
python ocean.py N out.wav   1 Patak (drops, low tone)  2 Alon (drops, soft waves)  3 Lalim (drops, warm low chord, a few piano notes)"""
import sys,os,json,subprocess,numpy as np
import beat
from sound_kit import Sound,SR,high,low,band
note=beat.sound_kit.note
H=os.path.dirname(os.path.abspath(__file__));K=json.load(open(H+'/../render/a01.json'))
def drip(s,n,deep=1.0,d=1.0):
    """One drop: a short tick as it lands, a bubble that rings and slides up a little, then a lower second ring."""
    f=note(n);t=np.arange(int(1.1*SR))/SR
    sl=f*(1+.42*np.clip((t-.012)/.055,0,1)**1.4);a=np.sin(2*np.pi*np.cumsum(sl)/SR)*np.exp(-t*17/d)*(1-np.exp(-t*700))
    u=np.maximum(t-.085,0);b=np.sin(2*np.pi*np.cumsum(f*.62*(1+.25*np.clip(u/.05,0,1)))/SR)*np.exp(-u*13/d)*(t>.085)*(1-np.exp(-u*500))*.45
    c=np.sin(2*np.pi*f*.25*t)*np.exp(-t*7/d)*(1-np.exp(-t*120))*.35*deep
    x=a+b+c+.05*high(s.noise(1.1)[:len(t)],3000)*np.exp(-t*420);return x/np.abs(x).max()
def sea(s,T,period=8.6,shift=0):
    """Slow far waves in stereo: they swell, break softly and draw back."""
    out=[]
    for ch in range(2):
        x=s.noise(T+.01);t=np.arange(len(x))/SR;p=((t+shift+.35*ch)/period)%1;e=np.where(p<.42,(p/.42)**2.2,((1-p)/.58)**1.7)
        y=low(band(x,110,900),700)*(.35+.65*e)+.33*band(x,900,3800)*e**2.2;out.append(y/np.abs(y).max())
    return np.stack(out,1)
#        time from the start of each part, note, strength, side. They fall in the pauses between sentences.
A=[(.02,'E5',1,-.1),(2.5,'B4',.8,.35),(4.4,'G5',.5,-.45),(8.5,'D5',.85,.1)]
B=[(1.1,'E5',.9,.3),(2.7,'B4',.8,-.35),(4.1,'F#5',.75,.4),(4.45,'B4',.4,-.1),(5.4,'E5',.8,0)]
C=[(0,'E4',1.5,0),(4.5,'B4',.75,.4),(6.4,'G5',.5,-.4),(8.64,'D5',.6,.25),(10.15,'E5',.9,.1)]
def write(N,out,LC=11.9):
    LA,LB=K['scenes'][1],K['reveal']-K['build'];R=LA+LB;T=R+LC;s=Sound(T,seed=50+N);gap=.95
    for q,P in((0,A),(LA,B),(R,C)):
        for t,n,g,p in P:
            if q+t<R-gap or q==R:s.at(q+t,drip(s,n,1.0 if q!=R or t else 2.2,1 if t or q!=R else 1.7),.30*g,pan=p,room=.9)
    tone={1:.10,2:.07,3:.15}[N]
    s.pad(0,R-.5,['E2','B2'],tone,2.2,.5,2.4);s.pad(R,T-1.6,['E2','B2','G3'] if N<3 else ['C2','G2','E3','B3'],tone*1.25,.5,1.5,2.3)
    if N==2:
        w=sea(s,T,8.6,-1.0);s.at(0,w,.34,room=.15)
    if N==3:
        for t0,t1,c in((0,4.8,['G3','B3']),(4.6,LA,['F#3','B3']),(LA-.2,LA+3.7,['E3','G3','C4']),(LA+3.5,R-.6,['D3','F#3','B3'])):s.pad(t0,t1,c,.075,1.3,1.1,2.0)
        for t,n,g in((1.8,'B4',.10),(4.3,'F#4',.08),(LA+.4,'G4',.10),(LA+3.4,'D4',.09),(R+.02,'E3',.16),(R+.02,'B3',.12),(R+3.5,'G4',.09),(R+6.2,'D4',.08),(R+8.7,'E4',.09)):s.at(t,s.piano(n,2.6,.8),g,pan=-.15,room=.8)
    s.at(R,s.impact(34,1.5,.08),.16,room=.7)
    raw=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',H+'/../../episodes/PRACTICAL-01-Floor-Tiles/narration/full-firm.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').astype(float)
    raw=high(raw,75);raw/=np.sqrt((raw[np.abs(raw)>.02]**2).mean());k=int(.012*SR);on=np.zeros(s.n,bool)
    for a,b,t in K['cues']:
        if t>=LA:
            if t<K['reveal'] or R+t-K['reveal']+b-a>T:continue
            t=R+t-K['reveal']
        x=raw[int(a*SR):int(b*SR)].copy();x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);s.at(t,x,.135,bus='voice');on[int(t*SR):int((t+b-a)*SR)]=True
    # quiet on purpose: the drop itself is 10 dB under the voice, and everything else sits far below the drop
    e=lambda x:10*np.log10((high(x,150)**2).mean()+1e-12);g=e(s.bus['voice'][on])-e(s.bus['music'][int((LA+1.1)*SR):int((LA+1.22)*SR)])-15
    w=np.hanning(int(.9*SR));w/=w.sum();q=beat.sound_kit.fftconvolve(np.where(on,0.,5.),w,'same');s.bus['music']*=10**((g+q[:,None])/20);s.wet*=10**((g+q[:,None])/20)
    s.silence(R-.45,R-.004);s.save(out,hall=3.4,size=.42,fade=1.2);print(json.dumps(dict(LA=LA,LB=LB,rest=LC,gain=round(g,1))))
if __name__=='__main__':write(int(sys.argv[1]),sys.argv[2])
