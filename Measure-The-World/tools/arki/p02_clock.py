"""One clock for picture and sound of the room paint Reel (voice: Ramon). Writes ../render/p02.json.
Measured start and end of every spoken phrase: episodes/PRACTICAL-02-Room-Paint/narration/full-ramon-cuts.json."""
import json,math,re,os
H=os.path.dirname(os.path.abspath(__file__));BPM=84;B=60/BPM
# (caption with | where a new line starts, words that open the later lines, silence added after the phrase)
S=[[("Magpipintura ka ng kuwarto?",[],.05),("Huwag muna!",[],0),("Baka kulang ka ng 10 liters.",[],.45)],
 [("4 meters by 3 meters |ang kuwarto mo.",["ang kuwarto"],.05),("12 square meters.",[],.12),("Kaya 1 can lang ang binili mo,",[],0),("4 liters.",[],.1),("Mali!",[],.5)],
 [("Sahig ang 12 square meters.",[],.05),("Pader ang pipinturahan!",[],.35),("Paikot ng kuwarto,",[],.30),("14 meters.",[],.35),("Times 2.4 meters na taas:",[],.05),("33.6 square meters.",[],.45),("Minus ang pinto at bintana:",[],.35),("mga 30 square meters.",[],.7)],
 [("Kaya ng 1 can |ang mga 30 square meters.",["ang mga"],.35),("Pero kulang pa rin!",[],.1),("1 coat pa lang iyan.",[],.55)],
 [("Sa bagong pader:",[],.05),("1 coat ng primer,",[],.15),("plus 2 coats ng pintura.",[],.45),("5 liters ng primer,",[],.2),("9 liters ng pintura.",[],.3),("14 liters lahat!",[],1.0)],
 [("Paano kung bago pa ang semento,",[],.1),("at pininturahan mo agad?",[],.25),("Puwedeng bumula |at matuklap ang pintura!",["at matuklap"],.8)],
 [("Patuyuin muna nang |14 to 28 days.",["fourteen"],.45),("Dapat malinis at tuyo |ang pader bago magpintura.",["ang pader"],.5)],
 [("At ito na,",[],.1),("ang bahay na gusto mo!",[],.45),("Sakto ang pintura,",[],.1),("at ikaw ang pumili ng kulay.",[],.25),("Anong kulay ang gusto mo?",[],.55),("I-comment pati ang haba,",[],0),("lapad, at taas ng kuwarto.",[],.25),("Kuwentahin natin!",[],0)]]
# moments the picture waits for: name -> (phrase, word it falls on, seconds after)
M=dict(huwag=(1,'',0),kulang=(2,'kulang',0),ten=(2,'ten',0),four=(3,'',0),three=(3,'three',0),sqm=(4,'',0),can=(5,'one',0),liters4=(6,'',0),mali=(7,'',0),sahig=(8,'',0),pader=(9,'',0),paikot=(10,'',0),m14=(11,'',0),taas=(12,'two',0),area=(13,'',0),minus=(14,'',0),pinto=(14,'pinto',0),bintana=(14,'bintana',0),net=(15,'',0),
 roll=(16,'one',0),rollend=(16,'square',.35),rin=(17,'kulang',0),coat1=(18,'',0),bago=(19,'',0),primer=(20,'',0),paint=(21,'two',0),five=(22,'',0),nine=(23,'',0),total=(24,'',0),semento=(25,'bago',0),agad=(26,'',0),bula=(27,'bumula',0),tuklap=(27,'matuklap',0),days=(28,'fourteen',0),d28=(28,'twenty-eight',0),malinis=(29,'malinis',0),tuyo=(29,'tuyo',0),
 bahay=(31,'',0),sakto=(32,'',0),ikaw=(33,'ikaw',0),kulay=(34,'',0),gusto=(34,'gusto',0),comment=(35,'',0))
CUT=json.load(open(H+'/../../episodes/PRACTICAL-02-Room-Paint/narration/full-ramon-cuts.json'));F=[c for s in S for c in s];assert len(F)==len(CUT)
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
paints=[[0,'#7FA08C'],[round(W['ikaw'],3),'#6C93B8'],[round(W['kulay'],3),'#E3B04B'],[round(W['gusto']+.35,3),'#D98B5F']]
hits=[round(build+x*B,4) for x in(5.5,6.15,6.8,8.0,9.4)]      # sala, kitchen, bedrooms, roof, garden
J=dict(bpm=BPM,beat=B,dur=dur,scenes=[round(v,4) for v in sc],cues=cues,cp=cp,w=W,build=round(build,4),hits=hits,reveal=round(reveal,4),last=cues[-1][2],paints=paints)
json.dump(J,open(H+'/../render/p02.json','w'));print('dur',dur,'scenes',[round(v,2) for v in sc],'build',round(build,2),'reveal',J['reveal'],'last',J['last'],'orbit',round(dur-reveal,2));print({k:round(v,2) for k,v in W.items()});print(paints)
