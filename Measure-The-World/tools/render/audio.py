"""Original music, effects and mix for EP03. python3 audio.py narration_dir out.wav"""
import sys,subprocess,wave,numpy as np
SR=44100;DUR=58.0;N=int(SR*DUR);nd,out=sys.argv[1:3];rng=np.random.default_rng(3)
def load(f):return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def add(b,x,t,g=1.):
    i=int(t*SR);x=x[:max(0,len(b)-i)];b[i:i+len(x)]+=x*g
T=lambda d:np.arange(int(d*SR))/SR
voice=np.zeros(N)
# (file, clip start, clip end, place at): cuts fall in the pauses between sentences
CUES=[(1,0,9,.5),(2,0,9,6.4),(3,0,4.05,16.5),(3,4.05,5.88,20.72),(3,5.88,7.28,25.18),(3,7.28,12,26.8),(4,0,4.45,30.6),(4,4.45,12,36.0-.19),(5,0,9,41.5),(6,0,9,49.5)]
C={i:load(f'{nd}/s{i}.mp3') for i in range(1,7)}
for i,a,b,t in CUES:
    x=C[i][int(a*SR):int(b*SR)].copy();f=int(.012*SR);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);add(voice,x,t)
def pluck(m,d=.9):  # bright marimba-like note
    f=440*2**((m-69)/12);t=T(d);return (np.sin(2*np.pi*f*t)*np.exp(-t*5)+.35*np.sin(2*np.pi*4*f*t)*np.exp(-t*16)+.12*np.sin(2*np.pi*2*f*t)*np.exp(-t*8))*np.minimum(1,t/.003)
music=np.zeros(N);beat=60/104
CH=[[60,64,67,72],[57,60,64,69],[53,57,60,65],[55,59,62,67]];PAT=[0,2,1,3,2,1,3,2]
for b in range(int(DUR/beat)):
    c=CH[(b//4)%4]
    for h in range(2):
        k=(b*2+h);add(music,pluck(c[PAT[k%8]]+12),(b+h/2)*beat,.16*(1 if h==0 else .75))
        t=T(.05);add(music,rng.normal(size=len(t))*np.exp(-t*90),(b+h/2)*beat,.018)
    if b%2==0:
        t=T(.5);f=440*2**((c[0]-24-69)/12);add(music,np.sin(2*np.pi*f*t)*np.exp(-t*4)*np.minimum(1,t/.006),b*beat,.3)
def noise(d,lo,hi):
    n=int(d*SR);F=np.fft.rfft(rng.normal(size=n));q=np.fft.rfftfreq(n,1/SR);F[(q<lo)|(q>hi)]=0;x=np.fft.irfft(F,n);return x/np.abs(x).max()
def pop(f=420):t=T(.12);return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*30)
def ding(m=88):t=T(1.2);f=440*2**((m-69)/12);return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in[(1,.6,4),(2.76,.25,7),(5.4,.1,12)])
def thud():t=T(.35);return np.sin(2*np.pi*(90*t-60*t*t))*np.exp(-t*12)
def whoosh():x=noise(.45,400,4000);return x*np.sin(np.linspace(0,np.pi,len(x)))**2
fx=np.zeros(N)
for t in(5.85,15.85,29.85,35.65,40.85,48.85,53.2):add(fx,whoosh(),t,.16)
for t,f in((.1,300),(2.55,420),(3.1,520),(10.3,480),(12.7,560),(17.8,420),(18.5,480),(19.4,560),(28.4,520)):add(fx,pop(f),t,.3)
p=noise(4.4,300,3500);k=T(4.4)[:len(p)];p*=np.minimum(1,k/.2)*np.minimum(1,(4.4-k)/.3)*(1+.3*np.sin(2*np.pi*7*k));add(fx,p,21.2,.09)
add(fx,ding(),25.25,.22);add(fx,ding(91),33.4,.16);add(fx,ding(93),39.2,.16)
for i in range(14):add(fx,pop(700+i*45),26.95+i*.07,.1)
add(fx,thud(),32.6,.5);add(fx,thud(),36.35,.4);add(fx,thud(),41.55,.8)
for i in range(19):add(fx,pop(380+i*22),41.95+i*.11,.13)
for i in range(4):add(fx,pop(500+i*70),50.05+i*.55,.2)
for i,m in enumerate((72,76,79,84)):add(fx,pluck(m+12,1.4),(53.5,54.46,55.5,55.75)[i],.3)
voice*=.9/np.abs(voice).max()
w=int(.12*SR);env=np.convolve(np.abs(voice),np.ones(w)/w,'same');duck=1-.62*np.clip(env/.05,0,1);duck=np.convolve(duck,np.ones(w)/w,'same')
fade=np.minimum(1,np.arange(N)/SR/.3)*np.minimum(1,(DUR-np.arange(N)/SR)/1.6)
mix=voice+music*duck*fade*.34+fx*(.35+.65*duck)
mix*=.9/np.abs(mix).max()
with wave.open(out,'wb') as f:f.setnchannels(1);f.setsampwidth(2);f.setframerate(SR);f.writeframes((mix*32767).astype('<i2').tobytes())
r=lambda x,m:20*np.log10(np.sqrt((x[m]**2).mean()));m=env>.03;print('voice over bed dB',round(r(voice,m)-r(music*duck*fade*.34+fx*(.35+.65*duck),m),1))
for i,a,b,t in CUES:
    for e in(a,b):
        j=int(e*SR);x=C[i]
        if 0<e<len(x)/SR:print('cut',i,e,'level',round(float(np.abs(x[j-400:j+400]).max()/np.abs(x).max()),3))
