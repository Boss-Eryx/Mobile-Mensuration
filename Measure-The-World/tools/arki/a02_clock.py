"""One clock for picture and sound of the floor tiles Reel, version 2 (English numbers and units). Writes ../render/a02.json.
Before the recording exists the length of each phrase is estimated from its syllables; afterwards give the real cuts: python a02_clock.py cuts.json
cuts.json = list of [start, end] in the recording, one for each phrase below."""
import json,math,re,sys,os
H=os.path.dirname(os.path.abspath(__file__));BPM=84;B=60/BPM;RATE=4.58 # vowel groups a second in the firm recording
# (spoken phrase, caption on screen, pause after it)
S=[[("Four meters by three meters na kuwarto.","4 meters by 3 meters na kuwarto.",.35),("Ilang tiles ang kailangan?","Ilang tiles ang kailangan?",.3),("Kung twelve ang sagot mo, kulang ka ng seventy-one tiles.","Kung 12 ang sagot mo, |kulang ka ng 71 tiles.",.9)],
 [("Sukatin muna ang sahig.","Sukatin muna ang sahig.",.3),("Length: four meters.","Length: 4 meters.",.4),("Width: three meters.","Width: 3 meters.",.45),("Four times three: twelve square meters.","4 times 3: |12 square meters.",.7)],
 [("Ngayon, ang tile.","Ngayon, ang tile.",.3),("Forty by forty centimeters.","40 by 40 centimeters.",.45),("I-convert sa meters: zero point four times zero point four.","I-convert sa meters: |0.4 times 0.4.",.35),("Zero point one six square meter lang bawat tile.","0.16 square meter lang bawat tile.",1.0)],
 [("Hatiin ang floor area sa tile area.","Hatiin ang floor area sa tile area.",.5),("Twelve divided by zero point one six: seventy-five tiles.","12 divided by 0.16: |75 tiles.",1.1)],
 [("Pero HUWAG munang bumili ng seventy-five.","Pero huwag munang bumili ng 75.",.3),("Sa three-meter na width, seven and a half tiles ang kasya.","Sa 3-meter na width, |7½ tiles ang kasya.",.7),("May puputulin,","May puputulin,",.35),("at may puwedeng mabasag.","at may puwedeng mabasag.",.8)],
 [("Ayon sa mga pag-aaral, two point five to eight percent ng tiles ang karaniwang nasasayang sa construction.","Ayon sa mga pag-aaral, |2.5% to 8% ng tiles ang |karaniwang nasasayang sa construction.",.6),("Kaya ten percent extra ang karaniwang payo: eighty-three tiles.","Kaya 10% extra ang karaniwang payo: |83 tiles.",.8),("Kung diagonal, fifteen to twenty percent.","Kung diagonal, |15% to 20%.",1.3)],
 [("Kung six tiles ang laman ng box: eighty-three divided by six.","Kung 6 tiles ang laman ng box: |83 divided by 6.",.4),("Fourteen boxes.","14 boxes.",.4),("Laging i-round up.","Laging i-round up.",.7)],
 [("Bilhin nang sabay-sabay, at pareho dapat ang batch number.","Bilhin nang sabay-sabay, |at pareho dapat ang batch number.",.35),("Baka magkaiba ang kulay.","Baka magkaiba ang kulay.",.9),("Hanapin din ang PS mark o ICC sticker.","Hanapin din ang PS mark |o ICC sticker.",.35),("Requirement iyan ng DTI.","Requirement iyan ng DTI.",.9)],
 [("I-save mo ito bago pumunta sa tindahan.","I-save mo ito bago pumunta sa tindahan.",.4),("Gaano kalaki ang kuwarto mo?","Gaano kalaki ang kuwarto mo?",.25),("I-comment ang length at width.","I-comment ang length at width.",.25)],
 [("Kuwentahin natin!","Kuwentahin natin!",0)]]
# points the picture waits for: name -> (phrase, word it falls on, seconds after)
M={2.3:(1,'',0),3.95:(2,'',0),4.3:(2,'ang',0),5.68:(2,'kulang',0),9.5:(4,'',0),9.6:(4,'',.1),10.15:(4,'four',0),11.4:(5,'',0),11.5:(5,'',.1),12.1:(5,'three',0),12.98:(6,'',-.02),13.0:(6,'',0),13.4:(6,'times',0),14.5:(6,'square',.1),
 18.2:(8,'',0),18.3:(8,'',.1),20.4:(9,'',0),20.41:(9,'',.01),21.8:(9,'zero',0),24.5:(10,'',0),27.5:(11,'floor',0),29.6:(12,'',0),32.2:(12,'seventy',0),32.36:(12,'seventy',.12),
 34.4:(13,'HUWAG',0),35.87:(14,'',0),36.1:(14,'',.2),36.2:(14,'',.3),36.4:(14,'three',.2),37.7:(14,'seven',0),38.3:(14,'half',0),38.4:(14,'half',.1),39.8:(15,'',0),39.85:(15,'',.05),40.9:(16,'mabasag',-.05),40.95:(16,'mabasag',0),41.5:(16,'mabasag',.5),
 'study':(17,'two',0),43.4:(18,'ten',0),45.2:(18,'eighty',0),45.3:(18,'eighty',.1),47.17:(19,'',-.03),47.2:(19,'',0),48.7:(19,'fifteen',0),51.9:(20,'laman',0),52.2:(20,'box',0),54.3:(21,'',0),55.3:(21,'',0),56.1:(22,'',0),56.12:(22,'',.02),57.0:(22,'round',0),
 59.4:(23,'pareho',0),60.6:(23,'batch',0),61.55:(24,'',-.05),61.6:(24,'',0),62.8:(25,'',-.55),'ps':(25,'PS',0),'icc':(25,'ICC',0),'dti':(26,'',0),65.7:(28,'',0)}
vg=lambda s:len(re.findall('[aeiou]+',s.lower()));F=[c for s in S for c in s]
cut=json.load(open(sys.argv[1])) if len(sys.argv)>1 else None
if cut:assert len(cut)==len(F)
up=lambda v:math.ceil(v/B-1e-6)*B
t=.30;q=0.;cues=[];sc=[];i=0;end=[]
for k,s in enumerate(S):
    if k==8:build=up(t-.1);t=build+12*B+.25;sc.append(build+12*B)
    elif k==9:pass
    elif k:c=up(t-.12);sc.append(c);t=c+.25
    else:sc.append(0.)
    for p,cap,g in s:
        a,b=cut[i] if cut else (q,q+vg(p)/RATE);q=b;cues.append([round(a,3),round(b,3),round(t,3)]);t+=b-a;end.append(t);t+=g;i+=1
def when(p,w,d):
    a,b,u=cues[p];s=F[p][0];x=(vg(s[:s.index(w)])/vg(s)) if w else 0;return round(u+(b-a)*x+d,3)
REST=12.1333 # reveal to end: the camera move around the finished room is already rendered at this length
reveal=build+10*B;dur=round((reveal+REST)*30)/30;assert end[-1]<dur-.8,(end[-1],dur)
J=dict(bpm=BPM,beat=B,dur=dur,scenes=[round(v,4) for v in sc],cues=cues,caps=[c[1] for c in F[:-1]],w={(k if isinstance(k,str) else '%g'%k):when(*v) for k,v in M.items()},build=round(build,4),hits=[round(build+x*B,4) for x in(6,6.5,7,7.5,8,8.5,9)],reveal=round(reveal,4),last=cues[-1][2],estimated=not cut)
json.dump(J,open(H+'/../render/a02.json','w'));print('estimated' if not cut else 'recorded','| dur',dur,'scenes',[round(v,2) for v in sc],'build',round(build,2),'reveal',J['reveal'],'last',J['last'],'voice end',round(end[-1],2))
