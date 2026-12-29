"""One clock for picture and sound of the floor tiles Reel, version 4 (hook, problem and solution shape; voice: Ramon). Writes ../render/a04.json.
Measured start and end of every spoken phrase: episodes/PRACTICAL-01-Floor-Tiles/narration/full-ramon-v4-cuts.json."""
import json,math,re,os
H=os.path.dirname(os.path.abspath(__file__));BPM=84;B=60/BPM
# (caption with | where a new line starts, words that open the later lines, silence added after the phrase)
S=[[("Bibili ka ng tiles?",[],.05),("Huwag muna!",[],0),("Baka kulang ka ng 71.",[],.55)],
 [("4 meters by 3 meters |ang kuwarto mo.",["ang kuwarto"],.05),("12 square meters.",[],.30),("Kaya 12 tiles ang binili mo.",[],.1),("Mali!",[],.55)],
 [("Magkaiba ang square meter |at ang tile.",["at ang tile"],.2),("Ang 40 by 40 centimeters |na tile,",["na tile"],.1),("0.16 square meter lang.",[],.45),("12 divided by 0.16:",[],.25),("75 tiles.",[],.7)],
 [("75 na ang binili mo.",[],.05),("Pero kulang pa rin!",[],.35),("May puputulin sa gilid,",[],.3),("at may puwedeng mabasag.",[],.6)],
 [("Plus 10 percent:",[],.35),("83 tiles.",[],.5),("Kung 6 tiles ang laman ng box,",[],.15),("14 boxes.",[],.45),("Laging i-round up.",[],.55)],
 [("Paano kung maubusan ka |habang nagkakabit?",["habang"],.3),("Bumalik ka sa tindahan,",[],.1),("pero ibang batch na.",[],.2),("Puwedeng magkaiba |ang kulay!",["ang kulay"],.75)],
 [("Bilhin nang sabay-sabay",[],0),("ang 14 boxes.",[],.35),("Pareho dapat |ang batch number.",["ang batch"],.35),("Hanapin din ang PS mark",[],0),("o ICC sticker.",[],.7)],
 [("At ito na,",[],.1),("ang bahay na gusto mo!",[],.45),("Sakto ang tiles,",[],.40),("at pareho ang kulay.",[],.4),("Gaano kalaki ang kuwarto mo?",[],.4),("I-comment ang haba at lapad.",[],.25),("Kuwentahin natin!",[],0)]]
# moments the picture waits for: name -> (phrase, word it falls on, seconds after)
M=dict(huwag=(1,'',0),kulang=(2,'kulang',0),n71=(2,'seventy',0),four=(3,'',0),three=(3,'three',0),sqm=(4,'',0),tiles12=(5,'twelve',0),mali=(6,'',0),
 sq=(7,'square',0),tile=(7,'tile',0),forty=(8,'forty',0),forty2=(8,'by',.1),m16=(9,'',0),div=(10,'',0),n75=(11,'',0),
 have=(12,'',0),rin=(13,'kulang',0),putol=(14,'puputulin',0),basag=(15,'mabasag',0),
 plus=(16,'',0),n83=(17,'',0),six=(18,'six',0),box=(18,'box',0),n14=(19,'',0),round=(20,'round',0),
 ubos=(21,'maubusan',0),store=(22,'',0),iba=(23,'ibang',0),kulay=(24,'magkaiba',0),
 buy=(25,'',0),buy14=(26,'fourteen',0),same=(27,'',0),batch=(27,'batch',0),ps=(28,'PS',0),icc=(29,'ICC',0),
 bahay=(31,'',0),sakto=(32,'',0),pareho=(33,'pareho',0),gaano=(34,'',0),comment=(35,'',0),haba=(35,'haba',0))
CUT=json.load(open(H+'/../../episodes/PRACTICAL-01-Floor-Tiles/narration/full-ramon-v4-cuts.json'));F=[c for s in S for c in s];assert len(F)==len(CUT)
vg=lambda s:len(re.findall('[aeiou]+',s.lower()));up=lambda v:math.ceil(v/B-1e-6)*B;BEATS=11
t=.30;cues=[];sc=[];i=0;end=[]
for k,s in enumerate(S):
    if k==len(S)-1:build=up(t-.1);reveal=build+BEATS*B;sc.append(reveal);t=reveal+.30
    elif k:c=up(t-.12);sc.append(c);t=c+.16
    else:sc.append(0.)
    for cap,_,g in s:
        a=max(0,CUT[i][1]-.05);b=min(CUT[i+1][1]-.05,CUT[i][2]+.30) if i+1<len(CUT) else CUT[i][2]+.16;cues.append([round(a,3),round(b,3),round(t,3)]);t+=b-a;end.append(t);t+=g;i+=1
def said(i,c):
    p,a,b=CUT[i];return cues[i][2]+a-cues[i][0]+(b-a)*vg(p[:c])/vg(p)
when=lambda p,w,d:round(said(p,CUT[p][0].index(w) if w else 0)+d,3)
cp=[[0,'']]
for i,(cap,br,g) in enumerate(F[:-1]):
    q=cap.split('|');w=['']+br;assert len(q)==len(w),cap
    cp+=[[when(i,v,-.04),c.strip()] for v,c in zip(w,q)];e=cues[i][2]+CUT[i][2]-cues[i][0]
    if cues[i+1][2]-e>.9:cp.append([round(e+.45,3),''])
W={k:when(*v) for k,v in M.items()};dur=round((end[-1]+1.75)*30)/30
hits=[round(build+x*B,4) for x in(5.5,6.15,6.8,8.0,9.4)]      # sala, kitchen, bedrooms, roof, garden
push=[round(end[31]+.02,3),round(W['pareho']+.12,3)]           # the camera goes in through the bedroom window
J=dict(bpm=BPM,beat=B,dur=dur,scenes=[round(v,4) for v in sc],cues=cues,cp=cp,w=W,build=round(build,4),hits=hits,reveal=round(reveal,4),push=push,last=cues[-1][2])
json.dump(J,open(H+'/../render/a04.json','w'));print('dur',dur,'scenes',[round(v,2) for v in sc],'build',round(build,2),'reveal',J['reveal'],'push',push,'last',J['last']);print({k:round(v,2) for k,v in W.items()})
