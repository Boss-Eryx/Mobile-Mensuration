"""Six background-music options for ARKI-BOY, all written here; players from sound_kit.py (Blender Motion Graphics Skill, MIT).
Each option is laid out on the same parts of the floor tiles Reel: hook with the voice, building without the voice, one silence, reveal and list.
python music_options.py N out.wav [solo]   N = 1..6; solo leaves the voice out. Prints the cut lengths."""
import sys,os,json,subprocess,functools,numpy as np
import beat
from sound_kit import Sound,SR,high,low
H=os.path.dirname(os.path.abspath(__file__));K=json.load(open(H+'/../render/a01.json'));A0,B0,RV=K['scenes'][1],K['build'],K['reveal']
OPT={1:('PULSO','Steady at focused',112,4,3.5,4),2:('GRID','Electronic, modern tech',126,5,4,5),3:('HEAD NOD','Hip-hop, cool at confident',100,4,3,4),
     4:('BLUEPRINT','Cinematic, seryoso at malaki',132,5,4,5),5:('SOLVE IT','Funky, parang nag-iimbestiga',108,4,3,4),6:('GONG AT KAWAYAN','Pinoy percussion, modern beat',104,4,3,4)}
class Band:
    """Keeps every note it has played once, so a 25 second piece takes seconds to write."""
    def __init__(s,S,bpm):s.S=S;s.B=60/bpm;s.m={}
    def __call__(s,t,kind,*a,g=.1,pan=0,room=0):
        k=(kind,)+a
        if k not in s.m:s.m[k]=getattr(s,'_'+kind)(*a) if hasattr(s,'_'+kind) else getattr(s.S,kind)(*a)
        s.S.at(t,s.m[k],g,pan,room)
    def _snap(s):x=high(s.S.clap(),1700)[:int(.12*SR)];return x*np.linspace(1,0,len(x))/np.abs(x).max()
    def _snare(s):a=s.S.clap();b=s.S.drum(185,.09);n=max(len(a),len(b));x=np.zeros(n);x[:len(a)]+=a*.8;x[:len(b)]+=b*.7;return x/np.abs(x).max()
    def _sub(s,n,d):t=np.arange(int((d+.08)*SR))/SR;f=beat.sound_kit.note(n);return np.tanh(1.7*np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t))*np.minimum(1,t/.006)*np.clip((d+.08-t)/.08,0,1)
    def _keys(s,n,d):a=s.S.piano(n,d,.7);b=s.S.struck(n,'gold',.01);n2=max(len(a),len(b));x=np.zeros(n2);x[:len(a)]+=a*.8;x[:len(b)]+=b*.35;t=np.arange(n2)/SR;return x*(1+.22*np.sin(2*np.pi*5.2*t))/1.2
    def _bowed(s,n,d,cut):return s.S.synth(n,d,cut,.012,.07)
def grid(q,p,kind,b,n,u):
    CH=[(['A3','C4','E4','A4'],'A1'),(['A3','C4','E4','G4'],'A1'),(['F3','A3','C4','E4'],'F1'),(['G3','B3','D4','G4'],'G1')];ch,r=CH[n%4];B=p.B;D=kind=='drop';up=1 if D else u if kind=='build' else 0
    for i in range(4):
        p(q+i*B,'kick',50,g=.30);p(q+(i+.5)*B,'hat',.06,g=.10 if D or kind=='build' else .07,pan=.2)
        p(q+(i+.5)*B,'synth',r[0]+'2',.13,420,.006,.05,g=.17)
        if D:p(q+(i+.75)*B,'synth',r[0]+'2',.09,700,.006,.05,g=.11)
    for i in(1,3):p(q+i*B,'clap',g=.17 if D else .12,room=.25)
    cut=[900,1300,1900,2700,3800][min(4,int(up*4)+(1 if kind=='talk' else 0))]
    for i in range(16):p(q+i*B/4,'synth',ch[(0,2,3,1,2,0,3,2)[i%8]][0]+('5' if i%8 in(2,6) else '4'),.07,cut,.004,.09,g=(.05+.035*up)*(1.2 if i%4==0 else .85),pan=.5*(-1)**i,room=.2)
    for i in((0,.75,1.5,2.5,3.25) if D else (0,1.5)):
        for x in ch[1:]:p(q+i*B,'synth',x,.14,cut+500,.006,.12,g=.05 if D else .035,room=.3)
def nod(q,p,kind,b,n,u):
    CH=[(['F3','A3','C4','E4'],'D2'),(['F3','A3','C4','E4'],'D2'),(['F3','Bb3','D4','A4'],'G1'),(['G3','C#4','E4','Bb4'],'A1')]
    CH=[(c,r) for c,r in CH];ch,r=CH[n%4];B=p.B;D=kind=='drop';sw=.58
    f=lambda x:q+(int(x)+(x-int(x) if x%1 in(0,) else (sw if x%1==.5 else .29 if x%1==.25 else .80)))*B
    for x in((0,.75,2.5) if n%2==0 else (0,1.75,2.5)):p(f(x),'kick',54,g=.32)
    for x in(1,3):p(q+x*B,'snare',g=.24,room=.18)
    if D and b%2:p(f(3.75),'snare',g=.09)
    for i in range(8):p(f(i/2),'hat',.03 if i%4!=3 else .08,g=.10 if i%2==0 else .065,pan=.25)
    if D or kind=='build':
        for x in(.75,1.25,2.75):p(f(x),'hat',.02,g=.05,pan=-.3)
    for x,d in((0,.5),(1.5,.3),(2.5,.55)):p(f(x),'sub',r,d*B*1.6,g=.17)
    for x,g in((0,1),(1.5,.7),(2.75,.45)):
        for i,c in enumerate(ch):p(f(x)+.006*i,'keys',c.replace('Bb','A#'),.7,g=.085*g*(1.15 if D else .9),pan=-.3+.2*i,room=.3)
    if D or n%2:
        for x,c in((0,'A4'),(.5,'C5'),(1.5,'D5'),(2.5,'A4'),(3.5,'G4')) if n%2==0 else ((0,'F4'),(1,'A4'),(1.5,'G4'),(3,'E4')):p(f(x),'struck',c,'gold',.03,g=.075 if D else .05,pan=.35,room=.5)
def blue(q,p,kind,b,n,u):
    CH=[(['C4','D#4','G4'],'C2'),(['C4','D#4','G#4'],'G#1'),(['A#3','D#4','G4'],'D#2'),(['A#3','D4','F4'],'A#1')];ch,r=CH[n%4];B=p.B;D=kind=='drop';v=1.25 if D else .8+.5*u if kind=='build' else .72
    pat=(0,1,2,1,0,1,2,1)
    for i in range(16 if D or kind=='build' else 8):
        st=.25 if D or kind=='build' else .5;x=ch[pat[i%8]];p(q+i*st*B,'bowed',x,.07,3000,g=.085*v*(1.35 if i%4==0 else .85),pan=-.35+.7*(i%2),room=.35)
    for i in(0,1.5,3):p(q+i*B,'bowed',r[:-1]+str(int(r[-1])+1),.14,1500,g=.12*v,room=.25)
    for i,g in(((0,1),(.75,.5),(1.5,.8),(2.5,.6),(3,.9),(3.5,.5)) if D or kind=='build' else ((0,.9),(1.5,.5),(3,.6))):p(q+i*B,'drum',58 if g>.7 else 82,.32,g=.30*v*g,room=.4)
    if D or kind=='build':
        for i in range(8):p(q+(i*.5+.25)*B,'hat',.03,g=.055,pan=.3)
        for i in(1,3):p(q+i*B,'snare',g=.15*v,room=.4)
    p.S.strings(q,q+4*B,[r]+ch[:2],.085*v,.12,.3,1.0)
    if D:
        p.S.choir(q,q+4*B,ch,.05,'oh',.1,.4)
        for i,c in zip((0,1.5,2,3),(('G5','F5','D#5','D5'),('C5','D5','D#5','G5'),('A#5','G5','F5','D#5'),('F5','D#5','D5','A#4'))[n%4]):p.S.strings(q+i*B,q+(i+.9)*B,[c],.07,.05,.25,1.4)
def solve(q,p,kind,b,n,u):
    B=p.B;D=kind=='drop';W=[('G1','G2','A#1','B1'),('C2','C3','C#2','D2'),('G1','G2','F2','F#2'),('D2','D3','C2','A#1')][n%4];CH=[['A#3','D4','F4'],['A#3','D#4','G4'],['A#3','D4','F4'],['C4','F#4','A4']][n%4]
    sw=lambda x:q+(int(x)+(.62 if x%1==.5 else x%1))*B
    for x,k,d in((0,0,.3),(.5,1,.12),(1.5,0,.18),(2,2,.28),(2.5,1,.12),(3,3,.28)):p(sw(x),'bass',W[k],d,1.6,g=.26,room=.05)
    for x in(1,3):p(q+x*B,'snap',g=.24,room=.35)
    for x in((0,1.5,2.5) if not D else (0,1,2,3)):p(sw(x),'kick',56,g=.22)
    for i in range(8):p(sw(i/2),'brush',g=.08 if i%2 else .05,pan=-.2);
    if D:
        for i in range(8):p(sw(i/2),'hat',.03,g=.07,pan=.3)
        for x in(1,3):p(q+x*B,'snare',g=.12,room=.2)
    for x in((.5,1.75,2.5,3.5) if D or kind=='build' else (.5,2.5)):
        for c in CH:p(sw(x),'pluck',c[:-1]+str(int(c[-1])+0),.07,1.8,g=.07,pan=.45,room=.12)
    T=(((0,'G4'),(.5,'A#4'),(1,'C5'),(1.5,'C#5'),(2,'D5'),(3.5,'A#4')),((0,'C5'),(1,'G4'),(1.5,'D#5'),(3,'D5')),((0,'G4'),(.5,'A#4'),(1.5,'D5'),(2,'F5'),(2.5,'D5'),(3.5,'C5')),((0,'F#4'),(1,'A4'),(2,'C5'),(3,'D5'),(3.5,'F#5')))[n%4]
    if kind!='talk' or n%2==0:
        for x,c in T:p(sw(x),'struck',c,'gold',.04,g=.095 if D else .06,pan=-.3,room=.45)
def gong(q,p,kind,b,n,u):
    B=p.B;D=kind=='drop';r=('E','E','C','D')[n%4];L=('E4','G4','A4','B4','D5','E5','G5')
    M=((0,3,1,3,2,3,1,0,0,3,1,3,4,3,2,1),(5,4,3,4,2,3,1,2,3,2,1,2,0,1,2,3))[n%2]
    for i in range(16):
        if kind=='talk' and i%4==3:continue
        p(q+i*B/4,'struck',L[M[i]],'steel',.12,g=(.085 if D else .055)*(1.3 if i%4==0 else .9),pan=.35*(-1)**(i//2),room=.3)
    for i in(0,2,3,5,6,8,10,11,13,14):p(q+i*B/4,'struck',('E5','B4')[i%2],'wood',.35,g=.16 if D or kind=='build' else .12,pan=-.55 if i%2 else .55,room=.12)
    p(q,'struck','E2','bell',.02,g=.20,room=.5);p(q+2*B,'struck','B2','bell',.02,g=.12,room=.5)
    for i,f,g in((0,70,1),(.75,120,.5),(1.5,95,.7),(2,70,.8),(2.75,120,.5),(3,95,.7),(3.5,120,.6)):p(q+i*B,'drum',f,.12,g=.17*g,pan=.15,room=.15)
    for i in((0,1,2,3) if D or kind=='build' else (0,2.5)):p(q+i*B,'kick',50,g=.27)
    for i in(1,3):p(q+i*B,'clap',g=.15 if D else .09,room=.2)
    for i in range(8):p(q+(i*.5+.25*(i%2==0)*0)*B,'hat',.03,g=.06 if i%2 else .035,pan=.3)
    for i,d in((0,.6),(1.5,.35),(2.5,.6)):p(q+i*B,'sub',r+('2' if r!='C' else '2'),d*B,g=.13)
    p.S.pad(q,q+4*B,[r+'3','B3','E4' if r!='D' else 'D4'],.07 if D else .045,.1,.4,1.5)
def balance(s,a,b,target=(-4.5,-4.0,-6.0,-14.0,-20.0)):
    # one gentle curve for the whole piece, so kick and bass do not hide the tune on a small speaker (no band moves more than 13 dB)
    E=((25,120),(120,500),(500,2000),(2000,6000),(6000,16000));C=[60,250,1000,3500,10000]
    x=s.bus['music'][a:b].mean(1);P=np.abs(np.fft.rfft(x))**2;f=np.fft.rfftfreq(len(x),1/SR);G=np.zeros(5)
    for _ in range(12):
        c=np.interp(np.log2(np.maximum(f,1)),np.log2(C),G);Q=P*10**(c/10);T=Q.sum()
        G+=.6*(np.array(target)-[10*np.log10(Q[(f>=u)&(f<v)].sum()/T+1e-12) for u,v in E]);G=np.clip(G-G[1],-13,13)
    for k in('music','wet'):
        y=s.bus['music'] if k=='music' else s.wet;n=len(y);c=np.interp(np.log2(np.maximum(np.fft.rfftfreq(n,1/SR),1)),np.log2(C),G);y[:]=np.fft.irfft(np.fft.rfft(y,axis=0)*10**(c/20)[:,None],n,axis=0)
def write(N,out,voice=True):
    name,mood,bpm,nA,nB,nC=OPT[N];B=60/bpm;BAR=4*B;LA,LB,LC=nA*BAR,nB*BAR,nC*BAR;s=Sound(LA+LB+LC+1.9,seed=30+N);R=LA+LB;gap=(2 if N==1 else 1.5)*B
    if N==1:beat.play(s,0,[('talk',4),('build',3),('hold',1),('drop',4),('end',1)])
    else:
        p=Band(s,bpm);f={2:grid,3:nod,4:blue,5:solve,6:gong}[N];n=0
        for kind,bars in(('talk',nA),('build',nB),('drop',nC)):
            q=dict(talk=0,build=LA,drop=R)[kind]
            for b in range(int(bars)):f(q+b*BAR,p,kind,b,b if kind=='drop' else n,(b+1)/bars);n+=1
        s.at(R-gap-2*B,s.riser(2*B,{2:'A3',3:'D3',4:'C3',5:'G3',6:'E3'}[N],12),.05,room=.3)
        for i in range(8):s.at(R-gap-2*B+i*B/4,s.drum(150,.08),.04+.02*i)
        s.at(R,s.impact(40,.9,.3),.24,room=.5)
        e=R+LC;c={2:['A2','E3','C4','A4'],3:['D2','A3','C4','F4'],4:['C2','G3','D#4','G4'],5:['G1','D3','A#3','F4'],6:['E2','B3','E4','B4']}[N]
        for i,x in enumerate(c):s.at(e+.01*i,s.piano(x,1.8,.4),.22,room=.5)
        s.at(e,s.kick(48),.32);s.at(e,s.impact(42,.6,.2),.14,room=.4)
    raw=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',H+'/../../episodes/PRACTICAL-01-Floor-Tiles/narration/full-firm.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').astype(float)
    raw=high(raw,75);raw/=np.sqrt((raw[np.abs(raw)>.02]**2).mean());k=int(.012*SR);on=np.zeros(s.n,bool);last=0
    for a,b,t in K['cues']:
        if t<A0:t=max(last+.12,t*LA/A0)
        elif t>=RV and R+t-RV+b-a<R+LC+1.4:t=R+t-RV
        else:continue
        x=raw[int(a*SR):int(b*SR)].copy();x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);s.at(t,x,.135,bus='voice');on[int(t*SR):int((t+b-a)*SR)]=True;last=t+b-a
    balance(s,int(LA*SR),int((R-gap)*SR))
    # level: compare voice and music above 200 Hz, which is what a phone speaker plays; the music rises 6 dB when nobody speaks
    e=lambda x:10*np.log10((high(x,200)**2).mean()+1e-12);g=e(s.bus['voice'][on])-e(s.bus['music'][on])-11
    w=np.hanning(int(.5*SR));w/=w.sum();q=beat.sound_kit.fftconvolve(np.where(on,0.,6.),w,'same')
    s.bus['music']*=10**((g+q[:,None])/20);s.wet*=10**(g/20)
    s.silence(R-gap,R-.004)
    if not voice:s.bus['voice'][:]=0
    s.save(out,fade=.8);print(json.dumps(dict(N=N,name=name,mood=mood,bpm=bpm,LA=LA,LB=LB,rest=LC+1.9,first_voice_ends=round(last,2),music_gain_db=round(g,1))))
if __name__=='__main__':write(int(sys.argv[1]),sys.argv[2],len(sys.argv)<4)
