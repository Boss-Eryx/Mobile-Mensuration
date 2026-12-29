"""ARKI-BOY sound, chosen by the owner on 2026-12-27: the Patak background (water drops, almost silent) and coins that drop with a different note on every movement.
For the hollow blocks Reel (voice: Ramon).
python coin_score_p03.py out.wav [coins|all]   Players and desk from sound_kit.py (Blender Motion Graphics Skill, MIT)."""
import sys,os,json,subprocess,numpy as np
import beat,ocean
from sound_kit import Sound,SR,high,low
note=beat.sound_kit.note
H=os.path.dirname(os.path.abspath(__file__));K=json.load(open(H+'/../render/p03.json'));SC,B,B0,ORB,HIT,LAST,D=K['scenes'],K['beat'],K['build'],K['reveal'],K['hits'],K['last'],K['dur']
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
    for i in range(8):coin(max(.02,-.85+i*.11+F(.7)),S[i],.07,-.35+.1*i,.45)                                # the first blocks land
    no(w['huwag'])
    for i in range(12):coin(w['kulang']-.12+i*.042,S[12-i],.04,-.3+.05*i,.4)                                # the missing wall
    coin(w['n250']+.04,'E4',.18,0,.6);coin(w['hb']+.05,'B4',.09)
    coin(w['four']+.75,'E5',.075,-.2);coin(w['three']+.7,'G5',.075,.25)
    for i in range(12):coin(w['sqm']+i*.07,S[i],.065,-.33+.06*i)                                            # twelve square metres are counted
    for i in range(5):coin(w['b150']-.1+i*.13+F(1.1),S[i*2],.08,-.2+.1*i,.45)                               # five layers of blocks land
    no(w['mali'])
    coin(w['sahig']+.02,'E5',.08)
    for i in range(4):coin(w['pader']+i*.12,S[2+i*2],.085,-.3+.2*i)                                          # four walls light up
    for i in range(4):coin(w['paikot']+.25+i*.3,S[1+i*2],.065,-.35+.23*i)                                   # and fold out
    coin(w['m14']+.65,'D6',.10,.2);coin(w['taas']+.4,'G5',.075,.35);coin(w['taas']+1.05,'E6',.10,0)
    coin(w['pinto']+.05,'B5',.10,-.3,bounce=('G5',),first=.14);coin(w['bintana']+.05,'A5',.10,.3,bounce=('E5',),first=.14)
    ok(w['net']+.05,1.1)
    for i in range(12):coin(w['per']+.25+i*.07,S[i],.045,-.4+.03*i,.4)                                      # blocks in one square metre
    a,z=w['per']+1.6,w['n381e']-.05
    for i in range(20):coin(a+(z-a)*(i+1)/20,S[min(12,i*13//20)],.04,-.45+.045*i,.4)                        # the wall fills up, a soft run
    ok(w['n381e']+.05,1.2);no(w['rin'])
    for i,n in enumerate(('E4','B6','G6','E6','D7')):coin(w['basag']+.18+i*.05,n,.11 if i==0 else .055,-.1+.1*i,.5)   # a block breaks
    for i in range(3):coin(w['putol']+.35+(.32,.27,.14)[i],S[8-i*2],.07,.2+.1*i,.4)                          # the cut ends fall
    a,z=w['plus']+.45,w['n400']+.15
    for i in range(19):coin(a+(z-a)*i/18,S[min(12,i*13//19)],.055,-.35+.04*i,.4)                            # nineteen spares
    ok(z+.1,1.2)
    for i in range(10):coin(SC[5]-.02+i*.05,S[i],.04,-.3+.06*i,.4)                                          # the house stands up, row by row
    coin(w['inch4']+.03,'B4',.10,-.2);coin(w['manipis']+.03,'G5',.10,.2)
    for i in range(6):coin(w['test']+i*.2,('E5','D6')[i%2],.035+.008*i,(-.3,.3)[i%2],.4)                     # shaking
    s.at(w['guho']+.35,s.impact(38,1.6,.10),.15,room=.7)
    for i in range(26):coin(w['guho']+.1+1.5*(i/26)**.8,S[max(0,12-i//2)],.045+.02*(i%5==0),rng.uniform(-.5,.5),.5)    # it comes down
    no(w['guho']+1.6)
    coin(w['inch6']+.02,'E5',.12,0,.5,bounce=('B5','E6'),first=.13)
    for i in range(9):coin(w['mm10']-.5+i*.05,S[i],.04,0,.4)
    coin(w['mm10']+.05,'D6',.09)
    for i in range(6):coin(w['patayo']+i*.13+.2,S[1+i],.075,-.4+.16*i)                                      # upright bars
    coin(w['cm40']+.35,'E6',.075,-.1)
    for i in range(3):coin(w['pahiga']+i*.17+.25,S[8+i],.075,.3-.3*i)                                       # bars across
    coin(w['cm60']+.35,'G6',.07,.35);coin(w['plano']+.03,'B5',.09);ok(w['engr']+.25)
    for u,n,g in((1.3,'E5',.13),(1.75,'G5',.13),(2.2,'A5',.13),(2.6,'B5',.13),(3.0,'E5',.08),(4.2,'G5',.09),(5.2,'E6',.07)):coin(b(u),n,g,rng.uniform(-.3,.3),.5,bounce=(('B5',) if u<3 else ()),first=.12)
    for t,(n,bn,g,d) in zip(HIT,[('G5',('D6',),.15,1.1),('A5',('E6',),.15,1.1),('B5',('G6',),.15,1.1),('E5',('B5','E6'),.21,1.35),('D6',('G6','B6'),.12,1.)]):coin(t,n,g,rng.uniform(-.35,.35),.5,bounce=bn,first=.13,d=d)
    for i in range(3):coin((w['sakto']-.05,w['sakto']+.35,w['tama'])[i],('E5','G5','B5')[i],.08,-.3+.3*i)
    for i in range(8):coin(w['tama']-.3+i*.11,S[3+i],.035,-.4+.11*i,.4)                                      # the steel draws itself
    coin(K['xray'][1]+.7,'D6',.06,.3)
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
        raw=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',H+'/../../episodes/PRACTICAL-03-Hollow-Blocks/narration/full-ramon.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').astype(float)
        raw=high(raw,75);raw/=np.sqrt((raw[np.abs(raw)>.02]**2).mean());f=int(.012*SR)
        for a,b,t in K['cues']:
            x=raw[int(a*SR):int(b*SR)].copy();x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);s.at(t,x,.135,bus='voice')
        e=lambda x:10*np.log10((high(x,250)**2).mean()+1e-12);v=s.bus['voice'];x=s.bus['fx']*.7
        for i,(a,b) in enumerate(zip(SC,SC[1:]+[D])):
            z=on&(tt>=a)&(tt<b)
            if z.any():print(f'scene {i+1}: voice over coins {e(v[z])-e(x[z]):.1f} dB, over background {e(v[z])-e(s.bus["music"][z])+6:.1f} dB')
    s.save(sys.argv[1],hall=2.6,size=.36,fade=.7)
