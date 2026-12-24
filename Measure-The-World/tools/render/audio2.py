"""Voice, original music and effects for one episode. python3 audio2.py EP out.wav"""
import sys,json,subprocess,wave,numpy as np
ep,out=sys.argv[1:3];K=json.load(open('cues.json'))[ep];SR=44100;D=K['dur'];N=int(SR*D);rng=np.random.default_rng(int(ep))
x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f"../../episodes/{K['voice']}/narration/full.mp3",'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def add(b,s,t,g=1.):
    i=int(t*SR);s=s[:max(0,len(b)-i)];b[i:i+len(s)]+=s*g
T=lambda d:np.arange(int(d*SR))/SR;hz=lambda m:440*2**((m-69)/12)
voice=np.zeros(N);f=int(.01*SR);pk=np.abs(x).max()
# Move every internal cut to the quietest 20 ms within 0.22 s.
def snap(t):
    if t<=0 or t>=len(x)/SR:return t
    c=np.arange(t-.22,t+.22,.005);r=[np.sqrt((x[int((u-.01)*SR):int((u+.01)*SR)]**2).mean()) for u in c];m=min(r)
    ok=[u for u,v in zip(c,r) if v<=m*1.5+1e-5];return float(min(ok,key=lambda u:abs(u-t)))
S={v:snap(v) for c in K['cues'] for v in c[:2]};K['cues']=[[S[a],S[b],t] for a,b,t in K['cues']]
for a,b,t in K['cues']:
    s=x[int(a*SR):int(b*SR)].copy();s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f);add(voice,s,t)
    if a>0:
        l=np.abs(x[int(a*SR)-300:int(a*SR)+300]).max()/pk
        if l>.03:print(f'EP{ep} cut {a:.2f} level {l:.2f}')
for p,q in zip(K['cues'],K['cues'][1:]):
    assert p[2]+min(p[1],len(x)/SR)-p[0]<=q[2]+.15,(p,q)
def pluck(m,d=.9):
    t=T(d);h=hz(m);return (np.sin(2*np.pi*h*t)*np.exp(-t*5)+.35*np.sin(8*np.pi*h*t)*np.exp(-t*16)+.12*np.sin(4*np.pi*h*t)*np.exp(-t*8))*np.minimum(1,t/.003)
music=np.zeros(N);beat=60/104;CH=[[60,64,67,72],[57,60,64,69],[53,57,60,65],[55,59,62,67]];PAT=[0,2,1,3,2,1,3,2]
for b in range(int(D/beat)):
    c=[m+K['key'] for m in CH[(b//4)%4]]
    for h in range(2):
        add(music,pluck(c[PAT[(b*2+h)%8]]+12),(b+h/2)*beat,.16*(1 if h==0 else .75));t=T(.05);add(music,rng.normal(size=len(t))*np.exp(-t*90),(b+h/2)*beat,.018)
    if b%2==0:t=T(.5);add(music,np.sin(2*np.pi*hz(c[0]-24)*t)*np.exp(-t*4)*np.minimum(1,t/.006),b*beat,.3)
def noise(d,lo,hi):
    n=int(d*SR);F=np.fft.rfft(rng.normal(size=n));q=np.fft.rfftfreq(n,1/SR);F[(q<lo)|(q>hi)]=0;s=np.fft.irfft(F,n);return s/np.abs(s).max()
def ding(m=88):t=T(1.2);return .2*sum(a*np.sin(2*np.pi*hz(m)*r*t)*np.exp(-t*k) for r,a,k in[(1,.6,4),(2.76,.25,7),(5.4,.1,12)])
def pop(h=420):t=T(.12);return .3*np.sin(2*np.pi*(h*t+h*3*t*t))*np.exp(-t*30)
def thud():t=T(.35);return .6*np.sin(2*np.pi*(90*t-60*t*t))*np.exp(-t*12)
def whoosh():s=noise(.45,400,4000);return .16*s*np.sin(np.linspace(0,np.pi,len(s)))**2
def zip_():
    s=np.zeros(int(.6*SR))
    for i in range(16):add(s,pop(500+i*50)[:1200]*.4,i*.035)
    return s
def slide():t=T(.7);return .16*np.sin(2*np.pi*(620*t-300*t*t))*np.sin(np.linspace(0,np.pi,len(t)))
def buzz():t=T(.35);return .1*np.sign(np.sin(2*np.pi*130*t))*np.minimum(1,(.35-t)/.08)
def tick():t=T(.04);return .25*np.sin(2*np.pi*2200*t)*np.exp(-t*140)
def scratch():s=noise(.35,2500,8000);return .1*s*np.abs(np.sin(np.linspace(0,9,len(s))))
FX=dict(pop=pop,ding=ding,thud=thud,zip=zip_,slide=slide,buzz=buzz,tick=tick,scratch=scratch);fx=np.zeros(N)
for n,t,*a in K['fx']:add(fx,FX[n](*a),t)
for t in K['scenes'][1:]+[K['end']]:add(fx,whoosh(),t-.15)
w0=[c for c in K['cues']][-1][2]
for i,m in enumerate((72,76,79,84)):add(fx,pluck(m+12,1.4),w0+(0,.95,1.95,2.2)[i],.3)
voice*=.9/np.abs(voice).max();w=int(.12*SR);env=np.convolve(np.abs(voice),np.ones(w)/w,'same');duck=np.convolve(1-.62*np.clip(env/.05,0,1),np.ones(w)/w,'same')
fade=np.minimum(1,np.arange(N)/SR/.3)*np.minimum(1,(D-np.arange(N)/SR)/1.4);bed=music*duck*fade*.34+fx*(.35+.65*duck);mix=voice+bed;mix*=.9/np.abs(mix).max()
with wave.open(out,'wb') as g:g.setnchannels(1);g.setsampwidth(2);g.setframerate(SR);g.writeframes((mix*32767).astype('<i2').tobytes())
r=lambda s,m:20*np.log10(np.sqrt((s[m]**2).mean()));m=env>.03;print(f'EP{ep} voice over bed {r(voice,m)-r(bed,m):.1f} dB')
