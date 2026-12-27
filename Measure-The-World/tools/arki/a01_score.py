"""Voice, original score and sounds of the first Arki-Boy Reel, on the same clock as the picture (a01.json).
Players come from sound_kit.py of the Blender Motion Graphics Skill (MIT). The piece itself is written for this film.
python a01_score.py out.wav [music|voice]   the last word saves one part alone, for checking"""
import sys,os,json,math,subprocess,numpy as np
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../../../.claude/skills/blender-motion-graphics/scripts');sys.path.insert(0,H+'/../../../.claude/skills/blender-motion-graphics/blender')
from sound_kit import Sound,SR,band,low,high,norm,secs
import physics,sound_kit
# the kit smooths its voice detector by plain convolution, which takes minutes on a film this long; same result through the FFT
class _np:
    def __getattr__(s,k):return getattr(np,k)
    def convolve(s,a,b,mode='full'):return np.maximum(sound_kit.fftconvolve(a,b,mode),0) if len(b)>1000 else np.convolve(a,b,mode)
sound_kit.np=_np()
K=json.load(open(H+'/../render/a01.json'));B=K['beat'];SC=K['scenes'];B0,ORB,HIT,LAST,D=K['build'],K['reveal'],K['hits'],K['last'],K['dur'];SH=ORB-.8*B;MP={round(a,2):b for a,b in K['map']}
def W(o):
    v=MP[round(o,2)];q=[c for c in K['cues'] if c[0]<=v+.02][-1];return q[2]+v-q[0]
s=Sound(D,seed=21);rng=s.rng;part=sys.argv[2] if len(sys.argv)>2 else 'all'
# ---- voice
raw=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',H+'/../../episodes/PRACTICAL-01-Floor-Tiles/narration/full-firm.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').astype(float)
raw=high(raw,75);raw/=np.sqrt((raw[np.abs(raw)>.02]**2).mean())
if part!='music':
    f=int(.012*SR)
    for a,b,t in K['cues']:
        x=raw[int(a*SR):int(b*SR)].copy();x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);s.at(t,x,.135,bus='voice')
# ---- score: E minor with its ninth, 84 to the minute, three players at a time
if part!='voice':
    CH=[(['E3','B3','F#4','G4'],'E2'),(['C3','G3','E4','B4'],'C2'),(['A3','E4','G4','B4'],'A1'),(['B3','E4','F#4','A4'],'B1')]
    PH=[['E5','B4','F#5','G4'],['E5','B4','G5','G4'],['E5','C5','G5','A4'],['D#5','B4','F#5','A4']]
    bars=int(D/(4*B))+1;lvl=lambda t:.55 if t<SC[1] else .8 if t<SC[3] else 1.0 if t<SC[4] else .75 if t<SC[5] else .95 if t<B0 else 1.0
    end=lambda t:t<B0-.02
    for i in range(0,bars,2):
        t=i*4*B
        if t>=B0:break
        c,b=CH[(i//2)%4];t1=min(t+8*B,B0+.3);s.pad(t,t1,c,.17*lvl(t),1.4,1.6)
        for k in range(2):
            if t+k*4*B<B0:s.at(t+k*4*B,s.bass(b,.9,.7),.20*lvl(t),room=.15)
    n=0
    while n*B<B0-.02:
        t=n*B;c=(n//8)%4;q=n%4;L=lvl(t)
        if t>.9:
            # a phrase of three notes going round inside bars of four: it never quite settles, like a thought
            s.at(t,s.piano(PH[c][n%3],1.5,.75),.115*L,pan=(-.25,.25,0)[n%3],room=.55)
            if t>SC[1] and q in(1,3) :s.at(t+B/2,s.piano(PH[c][3],1.1,.85),.055*L,pan=.35,room=.7)
        s.at(t,s.tick(3100 if q else 2300),.028*(1 if t<SC[3] else .8),pan=.3 if n%2 else -.3,room=.12)
        if t>=SC[3]-.02 and q==0:s.at(t,s.kick(46),.16*L)
        if t>=SC[5]-.02 and q==2:s.at(t,s.kick(46),.10*L);s.at(t+B/2,s.brush(),.02)
        n+=1
    # the warning: strings lean on a chord that wants to resolve
    s.strings(SC[4],SC[4]+3.4,['B2','F#3','A3'],.10,.5,1.2,.7);s.strings(W(59.40),W(62.80),['B2','F#3','C4'],.08,.8,.8,.7)
    # build: the pulse doubles, strings climb, then nothing at all
    for i in range(18):
        t=B0+i*B/2
        if t<SH:s.at(t,s.drum(50 if i%4==0 else 62,.3),(.24 if i%4==0 else .10)*(.7+.3*i/18));s.at(t+B/4,s.hat(.03),.018+.0012*i,pan=.4)
    for i,(c,b) in enumerate([(['E3','B3','G4'],'E2'),(['G3','D4','B4'],'G2'),(['A3','E4','C5'],'A2'),(['B3','F#4','D#5'],'B2')]):
        t=B0+i*2.3*B;s.strings(t,min(t+2.3*B,SH),c,.10+.025*i,.25,.25,.9+.12*i);s.at(t,s.bass(b,.7,1),.22)
        for j in range(4):
            if t+j*B/2<SH:s.at(t+j*B/2,s.piano(c[(j+1)%3],.8,.5),.09,pan=.3*(-1)**j,room=.4)
    s.at(SH-1.6*B,s.riser(1.6*B,'E3',12),.05,room=.3)
    # reveal: G major, the same four notes answered; then the pulse comes back smaller for the list
    s.at(ORB,s.impact(36,1.3,.25),.42,room=.6);s.pad(ORB,SC[8]+1.2,['G2','D3','B3','F#4','A4'],.26,.12,1.8,1.5);s.choir(ORB,SC[8]+.4,['D4','G4','B4'],.085,'oh',.2,1.6)
    for i,nn in enumerate(['G4','B4','D5','F#5']):s.at(ORB+i*B/2,s.piano(nn,2.4,.5),.22,pan=-.3+.2*i,room=.7)
    CE=[(['C3','G3','E4','B4'],'C2'),(['D3','A3','F#4','E5'],'D2'),(['E3','B3','G4','F#4'],'E2'),(['C3','G3','D4','B4'],'C2'),(['D3','A3','E4','F#4'],'D2')]
    t=SC[8];i=0
    while t<LAST-.6:
        c,b=CE[i%5];t1=min(t+3*B,LAST);s.pad(t,t1,c,.16,.7,1.0);s.at(t,s.bass(b,.9,.8),.19)
        for j in range(3):
            if t+j*B<LAST-.2:s.at(t+j*B,s.piano(c[3-j%3],1.4,.7),.10,pan=(-.25,.25,0)[j],room=.5);s.at(t+j*B,s.tick(2700),.022,room=.1)
        t+=3*B;i+=1
    s.pad(LAST,D-.4,['G2','D3','B3','D4'],.22,.3,1.6);
    for i,nn in enumerate(['G4','B4','F#5','G5']):s.at(LAST+i*B/2,s.piano(nn,2.2,.5),.19,pan=.3-.2*i,room=.7)
    s.at(LAST,s.impact(40,.8,.2),.22,room=.4)
    # ---- sounds of things
    fx=lambda t,x,g,p=0.,r=.25:s.at(t,x,g,p,r,'fx')
    stone=lambda g=1.:s.struck(float(rng.uniform(77,84)),'stone',.35)*g
    pen=lambda d:band(s.noise(d),1800,6500)*np.abs(np.sin(np.linspace(0,d*17,int(d*SR))))*np.sin(np.linspace(0,np.pi,int(d*SR)))**.5
    ok=lambda t:(fx(t,s.struck('B5','glass'),.10,.1,.5),fx(t+.1,s.struck('E6','glass'),.09,.2,.5))
    no=lambda t:(fx(t,s.struck('E3','wood'),.34,0,.4),fx(t+.13,s.struck('B2','wood'),.34,0,.4))
    fx(0,pen(1.7),.035,-.2);fx(.75,s.click(),.05);fx(1.1,s.click(),.05)
    h=W(3.95);T8=physics.hits(.8,.14)
    for i in range(12):
        for tt,v in T8:fx(h+i*.07+tt,stone(),.15*min(1,v/3.9),-.4+.03*i)
    no(W(5.68));fx(W(5.68)+.35,s.impact(44,.6,.2),.16)
    for v in(9.5,11.4):fx(W(v),pen(.7),.03);fx(W(v)+.7,s.click(),.06)
    for i in range(12):fx(W(13)+i*.13,s.struck(64+[0,2,4,7,9,12,14,16,19,21,24,26][i],'wood',.02),.11,-.3+.05*i)
    ok(W(14.5));fx(SC[2]+.1,s.whoosh(.8,160,900),.05);fx(W(18.2),pen(.6),.028);fx(W(21.8),s.click(1300),.08);fx(W(24.5)+.55,s.struck(74,'stone'),.3);ok(W(24.5)+.8)
    a,b=W(27.5),W(32.2)
    for k in range(80):fx(a+(b-a)*(k+1)/80,stone(),.075+.035*rng.random(),-.5+(k%10)/9,.3)
    ok(W(32.36));fx(W(32.36),s.impact(42,.8,.2),.18);no(W(34.4));fx(W(35.87)-.6,s.whoosh(1.1,140,800),.06)
    for j in range(7):fx(W(37.7)+j*.09,s.struck(67+j*2,'wood',.02),.10,-.3+.08*j)
    c=W(39.85);x=band(s.noise(.55),2600,8200)*np.minimum(1,np.linspace(0,8,int(.55*SR)))*np.linspace(1,.2,int(.55*SR));fx(c,x,.028,.2)
    for i in range(10):fx(c+.3+i*.03,stone(),.05,.4)
    c=W(40.95)
    for i in range(9):fx(c+i*.018+rng.random()*.012,s.struck(float(rng.uniform(80,96)),'glass' if i%3==0 else 'stone',.5),.10,rng.uniform(-.3,.3),.4)
    fx(c,s.impact(60,.35,.5),.16)
    for i in range(8):fx(W(43.4)+i*.16,stone(),.15,.35)
    ok(W(45.2)+.1);fx(W(47.2),s.whoosh(1.1,200,1000),.05)
    for i in range(4):fx(W(48.7)+i*.18,stone(),.15,.35)
    a=SC[6]+.35
    for i in range(6):fx(a+i*.16+.2,stone(),.13,-.3)
    q,b,e=W(51.9),W(52.2),W(55.3)
    for i in range(13):
        t=q if i==0 else b+(e-b)*i/13;fx(t,s.struck(45+i*.6,'wood',.15),.20,-.25 if i%2==0 else .25,.35);fx(t,s.impact(58,.22,.3),.10)
    ok(e+.05);fx(W(56.1)+.1,s.click(1500),.07);ok(W(57.0))
    for i in range(2):fx(SC[7]+.35+i*.35+physics.hits(.7,.14)[0][0],s.struck(43,'wood',.2),.28,-.3+.6*i);fx(SC[7]+.35+i*.35+.38,s.impact(52,.3,.3),.16)
    no(W(61.6));fx(W(62.8),s.whoosh(.6,250,1400),.06);ok(W(62.8)+.5)
    fx(B0,pen(.8),.03);fx(B0+B,s.grains(1.6*B,lambda u:60+120*u,(500,1700),.006),.10,0,.3);fx(B0+3*B,s.whoosh(1.0*B,300,2200),.055);fx(B0+4.5*B,s.whoosh(1.0*B,400,3000),.055)
    # what each piece is made of decides its knock: (pitch, matter, body, weight)
    for t,(n,m,g,w) in zip(HIT,[(76,'wood',.10,.0),(38,'wood',.40,.30),(36,'wood',.36,.26),(50,'wood',.30,.12),(69,'wood',.20,.0),(72,'stone',.30,.06),(88,'glass',.12,.03)]):
        fx(t,s.struck(n,m,.2),g,rng.uniform(-.3,.3),.4)
        if w:fx(t,s.impact(46,.4,.4),w)
    fx(HIT[0],s.cloth(.4,2),.05,.3);fx(ORB,s.click(1100),.22);fx(ORB+.02,s.struck('G5','bell'),.06,0,.7)
    for i in range(6):fx(SC[8]+.45+i*.32,s.tick(2400+120*i),.07,-.3+.12*i)
    s.silence(SH+.12,ORB-.004)
# quiet under the lesson, full size while the room is built
tt=np.arange(s.n)/SR;up=np.clip((tt-B0+.4)/.4,0,1)*np.clip((SC[8]+.6-tt)/1.0,0,1);g=(.56+.44*up)[:,None];s.bus['music']*=g;s.bus['fx']*=(.72+.28*up)[:,None];s.wet*=g
if part=='all':
    v=s.bus['voice'];w=np.hanning(int(.36*SR));lv=np.sqrt(np.maximum(0,sound_kit.fftconvolve((v**2).sum(1),np.ones(4800)/4800,'same')));talk=np.maximum(0,sound_kit.fftconvolve(np.clip(lv/.03,0,1),w/w.sum(),'same'))[:,None]
    m=s.bus['music']*10**(-6*talk/20);m-=band(s.bus['music'],900,4200)*.35*talk;f=s.bus['fx']*(1-.3*talk);on=lv>.04
    for i,(a,b) in enumerate(zip(SC,SC[1:8]+[B0,D])):
        q=on&(tt>=a)&(tt<b);e=lambda x:10*np.log10((x[q]**2).mean()+1e-12)
        if q.any():print(f'scene {i+1}: while speaking, voice is {e(v)-e(m):.1f} dB over music, {e(v)-e(f):.1f} over sounds, {e(v)-e(m+f):.1f} over both')
s.save(sys.argv[1],fade=.5)
