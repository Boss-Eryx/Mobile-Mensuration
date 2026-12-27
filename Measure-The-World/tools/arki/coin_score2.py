"""ARKI-BOY sound, chosen by the owner on 2026-12-27: the Patak background (water drops, almost silent) and coins that drop with a different note on every movement.
For version 2 of the floor tiles Reel (English numbers and units).
python coin_score2.py out.wav [coins|all]   Players and desk from sound_kit.py (Blender Motion Graphics Skill, MIT)."""
import sys,os,json,subprocess,numpy as np
import beat,ocean
from sound_kit import Sound,SR,high,low
note=beat.sound_kit.note
H=os.path.dirname(os.path.abspath(__file__));K=json.load(open(H+'/../render/a02.json'));SC,B,B0,ORB,HIT,LAST,D=K['scenes'],K['beat'],K['build'],K['reveal'],K['hits'],K['last'],K['dur']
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
            if t-last>=2.0 and not SC[8]-3.4<t<ORB:P.append((t,.85));last=t
            t+=.35
    P=[q for q in P if not B0<q[0]<ORB]+[(B0+u,.85) for u in(1.1,2.7,4.1,5.4)]
    N=['E5','B4','G5','D5','A4']
    for i,(t,g) in enumerate(sorted(P)):s.at(t,ocean.drip(s,N[i%5]),.30*g,pan=(-.1,.35,-.4,.2,-.25)[i%5],room=.9)
    s.at(ORB,ocean.drip(s,'E4',2.2,1.7),.45,room=.9);s.at(ORB,s.impact(34,1.5,.08),.16,room=.7)
    s.pad(0,ORB-.5,['E2','B2'],.10,2.2,.5,2.4);s.pad(ORB,D-1.6,['E2','B2','G3'],.125,.5,1.5,2.3)
def coins():
    S=SCALE;ok=lambda t:(coin(t,'B5',.085,.1),coin(t+.11,'E6',.10,.15));no=lambda t:(coin(t,'B4',.13,0,.5),coin(t+.14,'E4',.15,0,.5))
    coin(1.45,'E6',.07,-.3);coin(1.8,'B5',.07,.3);coin(W(2.3),'G5',.10,0,bounce=('B5','E6'))           # two measurements, then the question mark
    for i in range(12):coin(W(3.95)+i*.07+.40,S[i],.085+.003*i,-.4+.065*i)                                # twelve tiles land
    no(W(5.68));coin(W(5.68)+.35,'E4',.12)
    coin(W(9.5)+1.1,'E5',.085,-.2);coin(W(11.4)+.9,'G5',.085,.25)
    for i in range(12):coin(W(13)+i*.1,S[i],.085,-.33+.06*i)                                              # twelve square metres are counted
    ok(W(14.5));coin(W(18.2)+.5,'E6',.075,-.2);coin(W(18.2)+.9,'G6',.075,.2);coin(W(21.8)+.1,'A5',.08);coin(W(24.5)+.55,'E5',.14,0,bounce=('B5','G5','E6'));ok(W(24.5)+1.35)
    a,b=W(27.5),W(32.2);M=(0,2,4,3,5,4,6,5,7,6,8,7,9,8,7,9,10,9,11,10)
    for k in range(40):coin(a+(b-a)*(2*k+1)/80,S[M[k//2]] if k%2==0 else S[max(0,M[k//2]-2)],.042+.018*(k%4==0),-.5+(k%5)/4,.4)   # seventy-five tiles: a stream of coins that climbs
    ok(W(32.36));no(W(34.4))
    for j in range(7):coin(W(37.7)+j*.09,S[j],.075,-.3+.09*j)
    coin(W(38.4),'D6',.09,.2)
    for i in range(10):coin(W(39.85)+.05+i*.035,S[9-i],.045,-.4+.09*i)                                     # the offcuts slide down
    for i,n in enumerate(('E7','A5','G6','D5','B6','E5')):coin(W(40.95)+[0,.05,.09,.16,.27,.42][i],n,.11*.86**i,(-.4,.4,-.2,.3,0,-.3)[i],.5)   # a tile breaks: coins scatter
    for i in range(5):coin(SC[5]+1.0+i*.22,S[(0,2,3,4,6)[i]],.075,-.3+.12*i)                              # the bars of the chart grow
    coin(W('study')+1.5,'E6',.09,.35)
    for i in range(8):coin(W(43.4)+i*.16,S[i],.10,.35)
    ok(W(45.2)+.1)
    for i in range(7):coin(W(48.7)+i*.13,S[i+5],.075,.35)
    for i in range(6):coin(SC[6]+.55+i*.16,S[i],.09,-.3)
    q,b,e=W(51.9),W(52.2),W(55.3)
    for i in range(13):coin(q if i==0 else b+(e-b)*i/13,S[i],.088,-.3 if i%2==0 else .3,.45,bounce=(S[max(0,i-2)],),first=.09)             # boxes stack up
    ok(e+.05);coin(W(56.1)+.1,'A5',.08);ok(W(57.0))
    for i in range(2):coin(SC[7]+.35+i*.35+.378,('E5','G5')[i],.15,-.3+.6*i,bounce=(('B5','E6'),('B5','D6'))[i],first=.14)
    no(W(61.6));ok(W(62.8)+.5);coin(W('ps')+.05,'G5',.10,-.3,bounce=('D6',),first=.12);coin(W('icc')+.05,'B5',.10,.3,bounce=('E6',),first=.12);ok(W('dti')+.25)
    for i,n in enumerate(('E5','B5','G5')):coin(B0+(1,3,4.5)[i]*B,n,.10,(-.3,0,.3)[i],bounce=(('G5',),('E6',),('D6',))[i],first=.12)
    # every piece of furniture lands on its own note; big pieces are bigger, lower coins
    for t,(n,bn,g,d) in zip(HIT,[('E6',('G6',),.10,.9),('E5',('B5',),.20,1.3),('G5',('D6',),.19,1.3),('A5',('E6',),.15,1.1),('D6',('B6',),.11,.9),('B5',('G6',),.13,1.),('G6',('B6',),.12,.9)]):coin(t,n,g,rng.uniform(-.35,.35),.5,bounce=bn,first=.13,d=d)
    for i in range(6):coin(SC[8]+.5+i*.32,('E5','G5','A5','B5','D6','E6')[i],.085,-.3+.12*i)              # the list fills in
    coin(LAST+.05,'E5',.17,0,.55,bounce=('B5','G5','D6','E6','G6','E6'),first=.30,d=1.25)                  # signature: one coin settles under the name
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
        raw=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',H+'/../../episodes/PRACTICAL-01-Floor-Tiles/narration/full-english.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').astype(float)
        raw=high(raw,75);raw/=np.sqrt((raw[np.abs(raw)>.02]**2).mean());f=int(.012*SR)
        for a,b,t in K['cues']:
            x=raw[int(a*SR):int(b*SR)].copy();x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);s.at(t,x,.135,bus='voice')
        e=lambda x:10*np.log10((high(x,250)**2).mean()+1e-12);v=s.bus['voice'];x=s.bus['fx']*.7
        for i,(a,b) in enumerate(zip(SC,SC[1:]+[D])):
            z=on&(tt>=a)&(tt<b)
            if z.any():print(f'scene {i+1}: voice over coins {e(v[z])-e(x[z]):.1f} dB, over background {e(v[z])-e(s.bus["music"][z])+6:.1f} dB')
    s.save(sys.argv[1],hall=2.6,size=.36,fade=.7)
