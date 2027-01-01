"""One clock for picture and sound of the cool roof Reel (voice: Ramon). Writes ../render/p04.json.
Measured start and end of every spoken phrase: episodes/PRACTICAL-04-Cool-Roof/narration/full-ramon-cuts.json."""
import json,math,re,os
H=os.path.dirname(os.path.abspath(__file__));BPM=84;B=60/BPM
# (caption with | where a new line starts, words that open the later lines, silence added after the phrase)
S=[[("Mainit ba sa loob |ng bahay mo?",["ng bahay"],.2),("Huwag munang bumili |ng aircon!",["ng aircon"],.45),("Tingnan mo muna |ang bubong.",["ang bubong"],.6)],
 [("Sa tindi ng araw,",[],.05),("puwedeng umabot sa 65°C |ang bubong.",["ang bubong"],.45),("At bumababa ang init |na iyan sa kuwarto mo!",["na iyan"],.8)],
 [("Gawing puti!",[],.7),("Ang reflective na bubong, |puwedeng mas malamig |nang 28 degrees.",["puwedeng","nang"],.7),("Sa actual test,",[],.15),("lumamig din ang loob |ng bahay:",["ng bahay"],.2),("mga 1 degree sa araw,",[],.4),("at 1.6 degrees sa gabi.",[],.9)],
 [("Ilang litro |ang kailangan?",["ang kailangan"],.2),("8 by 6 meters |ang bahay mo.",["ang bahay"],.15),("48 square meters.",[],.35),("Kaya 13 liters |ang binili mo.",["ang binili"],.2),("Mali!",[],.55)],
 [("Mas malaki ang bubong |kaysa sahig!",["kaysa"],.3),("May sobra sa gilid,",[],.15),("kaya 9 by 7 meters:",[],.2),("63.",[],.5),("Nakahilig pa,",[],.25),("kaya times 1.07:",[],.25),("67 square meters.",[],.9),("Ilang litro iyan?",[],.25),("Basahin ang yield |sa lata.",["sa lata"],.35),("Halimbawa,",[],.05),("1 can,",[],.05),("4 liters:",[],.15),("30 square meters |bawat coat.",["bawat"],.75),("67 times 2 coats, |divided by 30:",["divided"],.45),("4.5 cans.",[],.6),("Times 4:",[],.15),("18 liters!",[],1.0)],
 [("Paano kung may kalawang |ang yero,",["ang yero"],.1),("at pininturahan mo agad?",[],.6),("Sayang ang pintura!",[],.15),("Puwedeng matuklap!",[],1.1)],
 [("Kuskusin muna |ang kalawang,",["ang kalawang"],.25),("hugasan, at patuyuin.",[],.65),("Tapos 1 coat |ng metal primer.",["ng metal"],.35),("Ang yield:",[],.05),("25 square meters |bawat can.",["bawat"],.35),("67 divided by 25,",[],.15),("times 4:",[],.15),("11 liters.",[],.55),("Saka ang 2 coats |na puti.",["na puti"],3.2)],
 [("At ito na,",[],.1),("ang bahay na gusto mo!",[],.45),("Maputi ang bubong, |at mas presko sa loob.",["at mas"],.7),("Ikaw,",[],.1),("ano ang kulay |ng bubong mo?",["ng bubong"],1.3),("I-comment ang kulay, |haba, at lapad ng bahay.",["haba"],.25),("Kuwentahin natin!",[],.45),("I-save ang video na ito |bago bumili ng pintura.",["bago"],.45),("At i-follow ang Arki-Boy |para sa susunod na kuwenta!",["para"],0)]]
# moments the picture waits for: name -> (phrase, word it falls on, seconds after)
M=dict(huwag=(1,'',0),aircon=(1,'aircon',0),tingnan=(2,'',0),bubong=(2,'bubong',0),araw=(3,'araw',0),umabot=(4,'umabot',0),c65=(4,'sixty',0),c65e=(4,'ang bubong',0),baba=(5,'bumababa',0),kuwarto=(5,'kuwarto',0),
 puti=(6,'puti',0),reflect=(7,'reflective',0),malamig=(7,'malamig',0),c28=(7,'twenty',0),test=(8,'',0),loob=(9,'loob',0),d1=(10,'one',0),n16=(11,'one',0),
 litro=(12,'',0),eight=(13,'',0),six=(13,'six',0),n48=(14,'',0),l13=(15,'thirteen',0),mali=(16,'',0),
 laki=(17,'',0),gilid=(18,'sobra',0),nine=(19,'nine',0),seven=(19,'seven',0),n63=(20,'',0),hilig=(21,'',0),t107=(22,'times',0),n67=(23,'',0),
 ilan=(24,'',0),yield_=(25,'yield',0),can=(27,'',0),l4=(28,'',0),n30=(29,'',0),s67=(30,'',0),two=(30,'two',0),div=(30,'divided',0),n45=(31,'',0),x4=(32,'',0),n18=(33,'',0),
 kalaw=(34,'kalawang',0),agad=(35,'pininturahan',0),sayang=(36,'',0),tuklap=(37,'matuklap',0),
 kuskus=(38,'',0),hugas=(39,'',0),tuyo=(39,'patuyuin',0),primer=(40,'one',0),n25=(42,'',0),p67=(43,'',0),px4=(44,'',0),n11=(45,'',0),puti2=(46,'two',0),
 bahay=(48,'',0),maputi=(49,'',0),presko=(49,'mas',0),ikaw=(50,'',0),kulay=(51,'kulay',0),comment=(52,'',0),kuwenta=(53,'',0),save=(54,'',0),follow=(55,'',0),arki=(55,'Arki',0))
CUT=json.load(open(H+'/../../episodes/PRACTICAL-04-Cool-Roof/narration/full-ramon-cuts.json'));F=[c for s in S for c in s];assert len(F)==len(CUT)
vg=lambda s:len(re.findall('[aeiou]+',s.lower()));up=lambda v:math.ceil(v/B-1e-6)*B;BEATS=11
t=.30;cues=[];sc=[];i=0;end=[]
for k,s in enumerate(S):
    if k==len(S)-1:build=up(t-.1);reveal=build+BEATS*B;sc.append(reveal);t=reveal+.30
    elif k:c=up(t-.12);sc.append(c);t=c+.16
    else:sc.append(0.)
    for cap,_,g in s:
        a=max(0,CUT[i][1]-.05);b=min(CUT[i+1][1]-.05,CUT[i][2]+.30) if i+1<len(CUT) else CUT[i][2]+.16;cues.append([round(a,3),round(b,3),round(t,3)]);t+=b-a;end.append(t);t+=g*.55;i+=1
def said(i,c):
    p,a,b=CUT[i];return cues[i][2]+a-cues[i][0]+(b-a)*vg(p[:c])/vg(p)
when=lambda p,w,d:round(said(p,CUT[p][0].index(w) if w else 0)+d,3)
cp=[[0,'']]
for i,(cap,br,g) in enumerate(F):
    q=cap.split('|');w=['']+br;assert len(q)==len(w),cap
    cp+=[[when(i,v,-.04),c.strip()] for v,c in zip(w,q)];e=cues[i][2]+CUT[i][2]-cues[i][0]
    if i+1<len(F) and cues[i+1][2]-e>.9:cp.append([round(e+.45,3),''])
W={k:when(*v) for k,v in M.items()};dur=round((end[-1]+2.3)*30)/30
hits=[round(build+x*B,4) for x in(5.5,6.15,6.8,8.0,9.4)]      # sala, kitchen, bedrooms, roof, garden
J=dict(bpm=BPM,beat=B,dur=dur,scenes=[round(v,4) for v in sc],cues=cues,cp=cp,w=W,build=round(build,4),hits=hits,reveal=round(reveal,4),last=cues[-1][2])
json.dump(J,open(H+'/../render/p04.json','w'));print('dur',dur,'scenes',[round(v,2) for v in sc],'build',round(build,2),'reveal',J['reveal'],'last',J['last']);print({k:round(v,2) for k,v in W.items()})
