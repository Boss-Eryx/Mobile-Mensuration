"""Floor tiles Reel, version 4 script. The owner's story shape (2026-12-28): hook, problem, solution, problem, solution, what-if problem, solution, then the finished house.
Taglish; figures, numbers, units and operations in English. Sources are the ones opened for version 2 (script_v2.py). Run from Measure-The-World. Writes SCRIPT-ArkiBoy-v4.txt."""
import math,re,json
from script_v3 import SRC,FIL
up=lambda x:math.ceil(round(x,6))
assert 4*3==12 and round(12/.16,6)==75 and up(75*1.1)==83 and 83-12==71 and 83-75==8 and up(83/6)==14
S=[("HOOK","[serious] Bibili ka ng tiles? Huwag muna! [firmly] Baka kulang ka ng seventy-one.","Boxes of tiles are drawn in lines. A red stop mark lands and the number 71 fills the screen.","KULANG NG 71 TILES?"),
("PROBLEM 1","[confidently] Four meters by three meters ang kuwarto mo. Twelve square meters. Kaya twelve tiles ang binili mo. [firmly] Mali!","Twelve tiles cover only one corner of the room. Red cross.","12 m² = 12 tiles? ✕"),
("SOLUTION 1","[confidently] Magkaiba ang square meter at ang tile. Ang forty by forty centimeters na tile, zero point one six square meter lang. Twelve divided by zero point one six: seventy-five tiles.","One tile sits inside a one-metre square, then tiles sweep across the floor up to 75.","12 ÷ 0.16 = 75 tiles ✓"),
("PROBLEM 2","[serious] Seventy-five na ang binili mo. Pero kulang pa rin! May puputulin sa gilid, at may puwedeng mabasag.","Top view: the last column is cut at the wall. One tile cracks.","75 tiles, kulang pa rin? ✕"),
("SOLUTION 2","[confidently] Plus ten percent: eighty-three tiles. Kung six tiles ang laman ng box, fourteen boxes. Laging i-round up.","Eight spare tiles drop on the pile, then the tiles pack into boxes. Small line: Karaniwang nasasayang: 2.5% to 8% (Chen et al., 2002).","75 + 10% = 83 tiles | 83 ÷ 6 = 14 boxes ✓"),
("WHAT IF","[curious] Paano kung maubusan ka habang nagkakabit? [serious] Bumalik ka sa tindahan, pero ibang batch na. Puwedeng magkaiba ang kulay!","The floor is almost done, with a hole left. New tiles of a different shade drop in.","PAANO KUNG MAUBUSAN KA?"),
("SOLUTION 3","[confidently] Bilhin nang sabay-sabay ang fourteen boxes. Pareho dapat ang batch number. Hanapin din ang PS mark o ICC sticker.","All the boxes line up with the same batch number, and the two tags appear.","SAME BATCH ✓ | PS MARK o ICC STICKER ✓"),
("THE HOUSE","[warmly] At ito na, ang bahay na gusto mo! Sakto ang tiles, at pareho ang kulay. Gaano kalaki ang kuwarto mo? I-comment ang haba at lapad. Kuwentahin natin!","No voice at first: walls, roof, paint and furniture build up from the drawing, then the lights come on in a finished, realistic house. The camera moves in to the tiled room.","83 TILES | 14 BOXES | ARKI-BOY")]
T="\n\n".join(s[1] for s in S);P=re.sub(r'\[.*?\] ?','',T)
assert not re.findall(FIL,P.lower()),re.findall(FIL,P.lower())
if __name__=='__main__':
    vg=len(re.findall('[aeiou]+',P.lower()));cuts=json.load(open('episodes/PRACTICAL-01-Floor-Tiles/narration/full-ramon-cuts.json'));rate=sum(len(re.findall('[aeiou]+',c[0].lower())) for c in cuts)/cuts[-1][2]
    o=["ARKI-BOY: FLOOR TILES REEL, VERSION 4 SCRIPT","Hook > Problem > Solution > Problem > Solution > What if > Solution > The house you wanted","","Status: FOR APPROVAL. Not recorded yet. Voice: Ramon - Steady and Heartfelt.",""]
    for i,(k,v,vis,tx) in enumerate(S,1):o+=["="*50,f"{i}. {k}","="*50,"Narration: "+re.sub(r'\[.*?\] ?','',v),"Visual: "+vis,"Text on screen: "+tx,""]
    o+=["="*50,"SOURCES (opened and read on 2026-12-27)","="*50]
    for i,(c,w,u,x) in enumerate(SRC,1):o+=[f"{i}. {c}","   "+w,"   "+u,"   Limit: "+x,""]
    open('episodes/PRACTICAL-01-Floor-Tiles/SCRIPT-ArkiBoy-v4.txt','w',encoding='utf-8-sig').write("\n".join(o))
    print(len(T),'characters;',vg,'vowel groups; voice about',round(vg/rate),'s at Ramon\'s pace');print(T)
