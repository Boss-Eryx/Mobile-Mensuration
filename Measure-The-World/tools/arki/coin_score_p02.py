"""ARKI-BOY sound, chosen by the owner on 2026-12-27: the Patak background (water drops, almost silent) and coins that drop with a different note on every movement.
For the room paint Reel (voice: Ramon).
python coin_score_p02.py out.wav [coins|all]   Players and desk from sound_kit.py (Blender Motion Graphics Skill, MIT)."""
import sys,os,json,subprocess,numpy as np
import beat,ocean
from sound_kit import Sound,SR,high,low
note=beat.sound_kit.note
H=os.path.dirname(os.path.abspath(__file__));K=json.load(open(H+'/../render/p02.json'));SC,B,B0,ORB,HIT,LAST,D=K['scenes'],K['beat'],K['build'],K['reveal'],K['hits'],K['last'],K['dur']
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
    no(w['huwag'])                                                                                          # stop
    for i in range(5):coin(w['kulang']+.05+i*.12,S[8-i*2],.06,-.3+.05*i,.4)                                 # the can runs dry
    for i,n in enumerate(('A5','G5','D6','E6')):coin(w['ten']+.06+i*.13,n,.085,.05+.12*i)
    coin(w['ten']+.62,'E4',.13)
    coin(w['four']+.75,'E5',.075,-.2);coin(w['three']+.7,'G5',.075,.25)
    for i in range(12):coin(w['sqm']+i*.07,S[i],.07,-.33+.06*i)                                             # twelve square metres are counted
    coin(w['can']+F(1.5),'E5',.15,.25,bounce=('B5','E6'),first=.14);no(w['mali'])
    coin(w['sahig']+.05,'E5',.08)
    for i,n in enumerate(('G5','A5','B5','D6')):coin(w['pader']+.05+i*.11,n,.08,-.3+.2*i)                   # four walls light up
    for i,n in enumerate(('E5','A5','D6','G6')):coin(w['paikot']+.40+i*.33,n,.085,-.3+.2*i)                 # and fold out flat
    coin(w['m14']+.6,'E6',.075,.1);coin(w['taas']+.35,'B5',.075,.4)
    for i in range(9):coin(w['area']+.06+i*.13,S[i],.05,-.4+.1*i,.4)                                        # the wall area is counted
    ok(w['area']+1.32);coin(w['pinto']+.5,'A5',.095,-.3,bounce=('E5',),first=.12);coin(w['bintana']+.5,'G5',.095,.3,bounce=('E5',),first=.12);ok(w['net']+.05)
    a,z=w['roll'],w['rollend']
    for i in range(11):coin(a+(z-a)*i/11,S[11-i],.042,-.45+.09*i,.4)                                        # one can empties along the wall
    no(w['rin'])
    for i,n in enumerate(('E6','B4','E4')):coin(w['coat1']+.05+i*.12,n,.08,.35)
    for t,n,bn in((SC[4]+.30,'E5','B5'),(w['primer']+.1,'G5','D6'),(w['paint']+.1,'B5','E6'),(w['paint']+.55,'D6','G6')):coin(t,n,.10,-.1,bounce=(bn,),first=.12)   # layers slide on
    for v,c in(('five',(('E5','B5'),('D6','G6'))),('nine',(('E5','B5'),('G5','D6'),('E6','A6')))):
        for i,(n,bn) in enumerate(c):coin(w[v]+i*.16+F(.7),n,.115,(-.4 if v=='five' else .15)+.15*i,bounce=(bn,),first=.11)
    ok(w['total']+.22,1.2)
    for i,(u,n) in enumerate(((.7,'E7'),(1.15,'B6'),(1.75,'D7'))):coin(SC[5]+u,n,.03,(-.4,.3,0)[i],.8)       # damp wall
    for i in range(9):coin(w['bula']-.05+i*.105,('B6','G6','D7','A6','E7','G6','B6','D7','E6')[i],.042,rng.uniform(-.5,.5),.5)   # bubbles
    for i,n in enumerate(('D6','A5','E5')):coin(w['tuklap']+.30+i*.21,n,.10,(-.3,.3,-.2)[i],.5)              # paint falls off
    no(w['tuklap']+.86)
    for i in range(14):coin(w['days']-.1+1.9*(2*i+1)/28,S[min(12,i)],.052 if i!=6 else .10,-.4+.06*i,.4)     # the calendar runs to day 28
    ok(w['malinis']+.1);ok(w['tuyo']+.1)
    for u,n,g in((1.3,'E5',.13),(1.75,'G5',.13),(2.2,'A5',.13),(2.6,'B5',.13),(3.0,'E5',.08),(4.2,'G5',.09),(5.2,'E6',.07)):coin(b(u),n,g,rng.uniform(-.3,.3),.5,bounce=(('B5',) if u<3 else ()),first=.12)
    for t,(n,bn,g,d) in zip(HIT,[('G5',('D6',),.15,1.1),('A5',('E6',),.15,1.1),('B5',('G6',),.15,1.1),('E5',('B5','E6'),.21,1.35),('D6',('G6','B6'),.12,1.)]):coin(t,n,g,rng.uniform(-.35,.35),.5,bounce=bn,first=.13,d=d)
    for i in range(3):coin(w['sakto']+.27+i*.2,('E5','G5','B5')[i],.07,-.3+.3*i)
    for i in range(4):coin(w['ikaw']-.08+i*.09,('E5','G5','A5','D6')[i],.05,-.3+.2*i)
    for (t,_),n,bn in zip(K['paints'][1:],('G5','B5','E6'),('D6','E6','B6')):coin(t+.02,n,.11,.1,bounce=(bn,),first=.13)   # a new colour rolls on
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
        raw=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',H+'/../../episodes/PRACTICAL-02-Room-Paint/narration/full-ramon.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').astype(float)
        raw=high(raw,75);raw/=np.sqrt((raw[np.abs(raw)>.02]**2).mean());f=int(.012*SR)
        for a,b,t in K['cues']:
            x=raw[int(a*SR):int(b*SR)].copy();x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);s.at(t,x,.135,bus='voice')
        e=lambda x:10*np.log10((high(x,250)**2).mean()+1e-12);v=s.bus['voice'];x=s.bus['fx']*.7
        for i,(a,b) in enumerate(zip(SC,SC[1:]+[D])):
            z=on&(tt>=a)&(tt<b)
            if z.any():print(f'scene {i+1}: voice over coins {e(v[z])-e(x[z]):.1f} dB, over background {e(v[z])-e(s.bus["music"][z])+6:.1f} dB')
    s.save(sys.argv[1],hall=2.6,size=.36,fade=.7)
