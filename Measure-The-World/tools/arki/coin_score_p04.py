"""ARKI-BOY sound, chosen by the owner on 2026-12-27: the Patak background (water drops, almost silent) and coins that drop with a different note on every movement.
For the cool roof Reel (voice: Ramon).
python coin_score_p04.py out.wav [coins|all]   Players and desk from sound_kit.py (Blender Motion Graphics Skill, MIT)."""
import sys,os,json,subprocess,numpy as np
import beat,ocean
from sound_kit import Sound,SR,high,low
note=beat.sound_kit.note
H=os.path.dirname(os.path.abspath(__file__));K=json.load(open(H+'/../render/p04.json'));SC,B,B0,ORB,HIT,LAST,D=K['scenes'],K['beat'],K['build'],K['reveal'],K['hits'],K['last'],K['dur']
def W(o):return K['w'][o if isinstance(o,str) else '%g'%o]
SCALE=['E5','G5','A5','B5','D6','E6','G6','A6','B6','D7','E7','G7','A7']     # one family of notes, so any two coins sound right together
s=Sound(D,seed=77);rng=s.rng;tt=np.arange(s.n)/SR
def ring(n,d=1.0):
    """A coin that rings: the bending modes of a loose metal disc, each split in two because no coin is perfectly round, and the touch of the edge."""
    f=note(n);t=np.arange(int(1.5*d*SR))/SR;y=0
    for r,a,k in((1,1,.34),(1.73,.16,.16),(2.33,.42,.20),(4.11,.24,.11),(6.30,.13,.06)):
        if f*r<15000:y=y+a*(np.sin(2*np.pi*f*r*t+rng.uniform(0,6))+.55*np.sin(2*np.pi*f*r*1.0035*t+rng.uniform(0,6)))*np.exp(-t/(k*d))
    y=y*(1-np.exp(-t*2600));y=y/np.abs(y).max()+.16*high(rng.standard_normal(len(t)),4500)*np.exp(-t*700);y=low(y,9000);return y/np.abs(y).max()*np.minimum(1,np.arange(len(t))[::-1]/1200)
memo={}
def coin(t,n,g=.1,pan=0.,room=.45,bounce=(),first=.17,d=1.0):
    """bounce: the notes of the next touches; the gaps shorten the way a real bounce does."""
    for i,m in enumerate((n,)+tuple(bounce)):
        if (m,d) not in memo:memo[m,d]=ring(m,d)
        s.at(t,memo[m,d],g*.62**i,pan+.12*i*(-1)**i,room,'fx');t+=first*.66**i
def background():
    P=[(.02,1.0)];last=.02;C=K['cues'];gaps=[(C[i][2]+C[i][1]-C[i][0],C[i+1][2]) for i in range(len(C)-1)]+[(C[-1][2]+C[-1][1]-C[-1][0],D)]
    for a,b in gaps:
        t=a+.1
        while t<b-.12:
            if t-last>=2.0 and not B0-.2<t<ORB:P.append((t,.85));last=t
            t+=.35
    P=[q for q in P if not B0<q[0]<ORB]+[(B0+u,.85) for u in(.45,2.55,4.75)]
    N=['E5','B4','G5','D5','A4']
    for i,(t,g) in enumerate(sorted(P)):s.at(t,ocean.drip(s,N[i%5]),.30*g,pan=(-.1,.35,-.4,.2,-.25)[i%5],room=.9)
    s.at(ORB,ocean.drip(s,'E4',2.2,1.7),.45,room=.9);s.at(ORB,s.impact(34,1.5,.08),.16,room=.7)
    s.pad(0,ORB-.5,['E2','B2'],.10,2.2,.5,2.4);s.pad(ORB,D-1.6,['E2','B2','G3'],.125,.5,1.5,2.3)
def coins():
    S=SCALE;ok=lambda t,g=1:(coin(t,'B5',.085*g,.1),coin(t+.11,'E6',.10*g,.15));no=lambda t:(coin(t,'B4',.13,0,.5),coin(t+.14,'E4',.15,0,.5));F=lambda h:(2*h/9.81)**.5;w=K['w'];b=lambda u:B0+u*B
    run=lambda a,z,n,g=.045,hi=13:[coin(a+(z-a)*(q+1)/n,S[min(12,q*hi//n)],g,-.45+.9*q/n,.4) for q in range(n)]
    run(.05,1.3,8,.055);coin(w['aircon']+.02,'G5',.10,-.3);no(w['aircon']+.62);coin(w['bubong']+.02,'E5',.13,0,.5,bounce=('B5',),first=.13)
    run(SC[1]+.1,w['umabot'],5,.035);run(w['umabot'],w['c65e'],12,.045);coin(w['c65e']+.03,'E4',.13,0,.5)               # the roof heats up
    for i in range(6):coin(w['baba']+.1+i*.24,S[8-i],.05,-.3+.12*i,.5)                                         # the heat sinks
    run(w['puti']-.05,w['puti']+.85,9,.055);ok(w['puti']+1.0)
    for i in range(6):coin(w['reflect']+.1+i*.3,S[6+i],.042,-.35+.14*i,.5)                                      # the rays bounce
    coin(w['c28']+.03,'E6',.12,0,.6,bounce=('G6','B6'),first=.15)
    coin(w['test']+.25,'E5',.08,-.35);coin(w['test']+.4,'B5',.08,.35);coin(w['d1']+.03,'G5',.10,-.3);coin(w['n16']+.03,'B5',.10,.3,bounce=('E6',),first=.13)
    run(SC[3]+.1,SC[3]+1.0,5,.05);coin(w['eight']+.6,'E5',.075,-.2);coin(w['six']+.65,'G5',.075,.25);run(w['n48'],w['n48']+.65,13,.045);coin(w['n48']+.65,'D6',.09)
    for i in range(4):coin(w['l13']-.25+i*.12+F(1.6),S[i*2],.09,-.3+.2*i,.45)                                   # four cans land
    no(w['mali'])
    run(w['laki'],w['laki']+1.0,7,.055);coin(w['gilid']+.03,'D6',.09);coin(w['nine']+.5,'E5',.075,-.2);coin(w['seven']+.5,'G5',.075,.25);coin(w['n63']+.03,'A5',.10)
    run(w['hilig'],w['hilig']+.95,6,.055);coin(w['t107']+.03,'B5',.08);ok(w['n67']+.05,1.2)
    coin(w['ilan']+.2,'E5',.10,0,.5,bounce=('B5',),first=.13);coin(w['yield_']+.03,'G5',.10)
    coin(w['can']+.03,'A5',.08,.2);coin(w['l4']+.03,'B5',.08,.25);coin(w['n30']+.03,'D6',.11,.2,bounce=('G6',),first=.13)
    coin(w['s67']+.35,'E5',.08,-.25);coin(w['two']+.35,'G5',.08,.25)
    for i in range(5):coin(w['div']+i*.2+.05,S[3+i],.075,-.35+.17*i,.45)                                         # four and a half cans
    coin(w['n45']+.03,'D6',.10);coin(w['x4']+.03,'B5',.07);ok(w['n18']+.05,1.25)
    for i in range(5):coin(w['kalaw']+i*.12,('E4','G5','E5','D6','B4')[i],.045,-.3+.15*i,.5)
    run(w['agad'],w['agad']+1.2,9,.05);no(w['sayang'])
    for i in range(22):coin(w['tuklap']-.05+1.35*i/22,S[max(0,12-i//2)],.045+.02*(i%5==0),rng.uniform(-.5,.5),.5)    # the paint falls off
    no(w['tuklap']+1.05)
    for i in range(14):coin(w['kuskus']-.05+i*.1,S[(i%2)*3+i//4],.04,-.4+.06*i,.35)                              # brushing
    for i in range(9):coin(w['hugas']+.05+i*.1,S[12-i],.045,rng.uniform(-.4,.4),.6)                              # water
    ok(w['tuyo']+.15);run(w['primer'],w['primer']+.85,8,.05);coin(w['n25']-.05,'D6',.09);coin(w['p67']+.03,'G5',.08);coin(w['px4']+.03,'A5',.08);ok(w['n11']+.05,1.2)
    run(w['puti2'],w['puti2']+.5,6,.055);run(w['puti2']+.6,w['puti2']+1.1,6,.055);ok(w['puti2']+1.25)
    for u,n,g in((1.3,'E5',.13),(1.75,'G5',.13),(2.2,'A5',.13),(2.6,'B5',.13),(3.0,'E5',.08),(4.2,'G5',.09),(5.2,'E6',.07)):coin(b(u),n,g,rng.uniform(-.3,.3),.5,bounce=(('B5',) if u<3 else ()),first=.12)
    for t,(n,bn,g,d) in zip(HIT,[('G5',('D6',),.15,1.1),('A5',('E6',),.15,1.1),('B5',('G6',),.15,1.1),('E5',('B5','E6'),.21,1.35),('D6',('G6','B6'),.12,1.)]):coin(t,n,g,rng.uniform(-.35,.35),.5,bounce=bn,first=.13,d=d)
    run(w['maputi'],w['maputi']+1.0,9,.05);coin(w['maputi']+.9,'E6',.10,0,.6,bounce=('G6',),first=.15)          # the roof turns white
    for i,d in enumerate((-.35,.35,1.05)):coin(w['kulay']+d+.15,('E5','A5','D6')[i],.11,(-.3,0,.3)[i],.5,bounce=(('B5','E6','G6')[i],),first=.12)   # red, green, blue
    coin(w['comment']+.1,'G5',.10,-.2);[coin(w['comment']+.45+i/11,S[4+(i*5)%7],.028,-.2+.03*i,.3) for i in range(13)]   # typing
    coin(w['save']+.05,'B5',.09);coin(w['save']+.6,'E6',.11,.1,bounce=('B6',),first=.12)
    coin(LAST+.05,'E5',.12,0,.5,bounce=('B5',),first=.15)
    coin(w['arki']+.55,'E5',.17,0,.55,bounce=('B5','G5','D6','E6','G6','E6'),first=.30,d=1.25)                  # signature: the FOLLOW button is pressed and one coin settles
if __name__=='__main__':
    part=sys.argv[2] if len(sys.argv)>2 else 'all';on=np.zeros(s.n,bool);G=-10.4
    if part=='all':
        background()
        for a,b,t in K['cues']:on[int(t*SR):int((t+b-a)*SR)]=True
        w=np.hanning(int(.9*SR));w/=w.sum();q=10**((-15.1+beat.sound_kit.fftconvolve(np.where(on,0.,5.),w,'same'))/20)[:,None];s.bus['music']*=q;s.wet*=q
    coins()
    h=(1-np.clip((tt-(HIT[-1]+.16))/.28,0,1)*(tt<ORB-.004))[:,None]
    for k in s.bus:s.bus[k]*=h
    s.wet*=h
    if part=='all':
        raw=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',H+'/../../episodes/PRACTICAL-04-Cool-Roof/narration/full-ramon.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').astype(float)
        raw=high(raw,75);raw/=np.sqrt((raw[np.abs(raw)>.02]**2).mean());f=int(.012*SR)
        for a,b,t in K['cues']:
            x=raw[int(a*SR):int(b*SR)].copy();x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);s.at(t,x,.135,bus='voice')
        e=lambda x:10*np.log10((high(x,250)**2).mean()+1e-12);v=s.bus['voice'];x=s.bus['fx']*.7
        for i,(a,b) in enumerate(zip(SC,SC[1:]+[D])):
            z=on&(tt>=a)&(tt<b)
            if z.any():print(f'scene {i+1}: voice over coins {e(v[z])-e(x[z]):.1f} dB, over background {e(v[z])-e(s.bus["music"][z])+6:.1f} dB')
    s.save(sys.argv[1],hall=2.6,size=.36,fade=.7)
