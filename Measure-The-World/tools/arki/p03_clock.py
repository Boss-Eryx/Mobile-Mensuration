"""One clock for picture and sound of the hollow blocks Reel (voice: Ramon). Writes ../render/p03.json.
Measured start and end of every spoken phrase: episodes/PRACTICAL-03-Hollow-Blocks/narration/full-ramon-cuts.json."""
import json,math,re,os
H=os.path.dirname(os.path.abspath(__file__));BPM=84;B=60/BPM
# (caption with | where a new line starts, words that open the later lines, silence added after the phrase)
S=[[("Magpapatayo ka ng kuwarto?",[],.05),("Huwag muna!",[],0),("Baka kulang ka ng 250",[],0),("hollow blocks.",[],.5)],
 [("4 meters by 3 meters |ang kuwarto mo.",["ang kuwarto"],.05),("12 square meters.",[],.3),("Kaya 150 hollow blocks |ang binili mo.",["ang binili"],.15),("Mali!",[],.5)],
 [("Sahig ang 12 square meters.",[],.05),("Pader ang itatayo!",[],.3),("Paikot,",[],.45),("14 meters.",[],.35),("Times 2.4 meters na taas,",[],.35),("minus ang pinto at bintana:",[],.35),("mga 30 square meters.",[],.6),("12.5 blocks |bawat square meter:",["bawat"],.4),("381 hollow blocks.",[],1.0)],
 [("381 na ang binili mo.",[],.05),("Pero kulang pa rin!",[],.35),("May mababasag,",[],.35),("at may puputulin sa kanto.",[],.7)],
 [("Plus 5 percent:",[],.35),("400 hollow blocks!",[],.8)],
 [("Paano kung lumindol,",[],.2),("at 4-inch na blocks |at manipis na bakal |ang ginamit mo?",["at manipis","ang ginamit"],.3),("Sa actual test,",[],.1),("gumuho ang ganitong bahay!",[],1.3)],
 [("6-inch na hollow blocks |ang gamitin.",["ang gamitin"],.3),("10 millimeter na bakal:",[],.3),("patayo,",[],.1),("bawat 40 centimeters.",[],.35),("Pahiga,",[],.1),("bawat 60 centimeters.",[],.4),("At magpagawa ng plano |sa engineer.",["sa engineer"],.6)],
 [("At ito na,",[],.1),("ang bahay na gusto mo!",[],.5),("Sakto ang hollow blocks,",[],.35),("at tama ang bakal.",[],.6),("Gaano kalaki ang kuwarto mo?",[],.35),("I-comment ang haba,",[],0),("lapad, at taas.",[],.25),("Kuwentahin natin!",[],0)]]
# moments the picture waits for: name -> (phrase, word it falls on, seconds after)
M=dict(huwag=(1,'',0),kulang=(2,'kulang',0),n250=(2,'two',0),hb=(3,'',0),four=(4,'',0),three=(4,'three',0),sqm=(5,'',0),b150=(6,'one',0),mali=(7,'',0),
 sahig=(8,'',0),pader=(9,'',0),paikot=(10,'',0),m14=(11,'',0),taas=(12,'two',0),minus=(13,'',0),pinto=(13,'pinto',0),bintana=(13,'bintana',0),net=(14,'thirty',0),per=(15,'',0),n381=(16,'',0),n381e=(16,'one',0),
 have=(17,'',0),rin=(18,'kulang',0),basag=(19,'mababasag',0),putol=(20,'puputulin',0),plus=(21,'',0),n400=(22,'',0),
 lindol=(23,'lumindol',0),inch4=(24,'four',0),manipis=(24,'manipis',0),test=(25,'',0),guho=(26,'',0),
 inch6=(27,'',0),mm10=(28,'',0),patayo=(29,'',0),cm40=(30,'forty',0),pahiga=(31,'',0),cm60=(32,'sixty',0),plano=(33,'plano',0),engr=(33,'engineer',0),
 bahay=(35,'',0),sakto=(36,'',0),tama=(37,'tama',0),gaano=(38,'',0),comment=(39,'',0))
CUT=json.load(open(H+'/../../episodes/PRACTICAL-03-Hollow-Blocks/narration/full-ramon-cuts.json'));F=[c for s in S for c in s];assert len(F)==len(CUT)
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
xr=[round(W['sakto']-.15,3),round(W['gaano']+.05,3)]      # the finished house shows its blocks and steel, then closes again
J=dict(bpm=BPM,beat=B,dur=dur,scenes=[round(v,4) for v in sc],cues=cues,cp=cp,w=W,build=round(build,4),hits=hits,reveal=round(reveal,4),xray=xr,last=cues[-1][2])
json.dump(J,open(H+'/../render/p03.json','w'));print('dur',dur,'scenes',[round(v,2) for v in sc],'build',round(build,2),'reveal',J['reveal'],'xray',xr,'last',J['last']);print({k:round(v,2) for k,v in W.items()})
