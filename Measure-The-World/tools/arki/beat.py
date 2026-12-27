"""ARKI-BOY theme, upbeat but serious: E minor, 112 to the minute. Written for this page; players from sound_kit.py (Blender Motion Graphics Skill, MIT).
play(s, t0, plan) puts the theme on a Sound. plan is a list of (kind, bars): intro | talk | lift | build | hold | drop | list | end
python beat.py sample.wav   writes a 41 s sample"""
import sys,os,numpy as np
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../../../.claude/skills/blender-motion-graphics/scripts')
import sound_kit
from sound_kit import Sound,SR,low,high,band
class _np:
    def __getattr__(s,k):return getattr(np,k)
    def convolve(s,a,b,mode='full'):return np.maximum(sound_kit.fftconvolve(a,b,mode),0) if len(b)>1000 else np.convolve(a,b,mode)
sound_kit.np=_np()
BPM=112;B=60/BPM;BAR=4*B
MIN=[('E2',['E4','G4','B4','E5']),('C2',['E4','G4','C5','E5']),('G2',['D4','G4','B4','D5']),('D2',['D4','F#4','A4','D5'])]
MAJ=[('G2',['D4','G4','B4','D5']),('D2',['D4','F#4','A4','D5']),('E2',['E4','G4','B4','E5']),('C2',['E4','G4','C5','E5'])]
HOOK=['E5','B4','F#5','G5'];ARP=[0,2,1,3,2,0,3,1,0,2,1,3,2,3,1,2]
def play(s,t0,plan):
    t=t0;n=0
    for kind,bars in plan:
        full=kind in('drop','list');CH=MAJ if full else MIN
        lv={'intro':.8,'talk':.72,'lift':.95,'build':1.05,'hold':0,'drop':1.15,'list':.85,'end':.9}[kind]
        for b in range(bars):
            root,ch=CH[(b if full or kind=='build' else n)%4];T=t+b*BAR;u=(b+1)/bars
            if kind=='hold':continue
            if kind=='end':
                s.pad(T,T+BAR*1.1,['G2','D3','B3','D4'],.20,.05,1.4)
                for i,q in enumerate(['G4','B4','D5','G5']):s.at(T+i*B/2,s.piano(q,1.8,.45),.2,pan=-.3+.2*i,room=.5)
                s.at(T,s.kick(46),.34);s.at(T,s.bass('G1',1.4,.8),.26);continue
            s.pad(T,T+BAR+.1,[root.replace('2','3')]+ch[:3],.075*lv,.12,.35,1.5)
            # bass: eighths with a push before the third beat
            for i,(q,g,o) in enumerate([(0,1,0),(.5,.55,0),(1,.75,0),(1.5,.9,1),(2.5,.9,0),(3,.7,0),(3.5,.8,1)]):
                x=s.bass(root if not o else root[:-1]+'3',.32,.55+.35*(kind in('lift','build','drop')));s.at(T+q*B,x,.135*lv*g)
            # sixteenths: a muted machine-like figure, brighter as the piece opens up
            for i in range(16):
                if kind=='intro' and b==0 and i%2:continue
                x=s.pluck(ch[ARP[i]],.16,{'intro':.9,'talk':.8,'lift':1.3,'build':1.0+.8*u,'drop':1.6,'list':1.0}[kind]);s.at(T+i*B/4,x,.105*lv*(1.25 if i%4==0 else 1 if i%2==0 else .72),pan=.45*(-1)**i,room=.12)
            # piano: the four-note Arki-Boy hook, on the off-beats
            if kind!='build' and (b%2==0 or full):
                for q,nn in zip((0,1.5,2.5,3.25),HOOK if not full else ['D5','G5','F#5','B5']):s.at(T+q*B,s.piano(nn,.9,.5),.135*lv,pan=.12,room=.4)
            # drums
            four=kind in('lift','drop','build')
            for q in ((0,1,2,3) if four else (0,2.5)):s.at(T+q*B,s.kick(52),.25*lv)
            if kind=='build':
                for i in range(4*(1+(u>.5))*(1+(u>.99))):
                    d=4/(4*(1+(u>.5))*(1+(u>.99)));s.at(T+i*d*B,s.drum(150,.09),.05+.10*u)
                s.strings(T,T+BAR,ch[:3],.05+.05*u,.05,.15,1.0+.5*u)
            else:
                for q in(1,3):s.at(T+q*B,s.clap(),(.17 if kind in('talk','intro','list') else .24)*lv,room=.2)
            for i in range(16 if four else 8):
                q=i*(.25 if four else .5);s.at(T+q*B,s.hat(.028 if (i%4!=2) else .05),(.075 if four else .085)*lv*(1.5 if q%1==.5 else .8),pan=.3)
            if full and b%4==0:s.at(T,s.impact(40,.9,.3),.20,room=.4)
            n+=1
        if kind=='build':s.at(t+bars*BAR-2*B-.02,s.riser(2*B,'E3',12),.055,room=.25)
        if kind=='drop':s.strings(t,t+bars*BAR,['G4','B4','D5'],.055,.1,.6,1.2)
        t+=(.5 if kind=='hold' else 1)*bars*BAR
    return t
if __name__=='__main__':
    P=[('intro',2),('talk',4),('lift',4),('build',2),('hold',1),('drop',4),('end',1)];D=sum(.5*n if k=='hold' else n for k,n in P)*BAR+1.2
    s=Sound(D,seed=8);play(s,0,P);h=12*BAR;s.silence(h+.05,h+.5*BAR-.004);s.save(sys.argv[1],fade=.6);print('hold at',round(h,2),'drop at',round(h+.5*BAR,2))
