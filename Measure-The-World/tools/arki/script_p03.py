"""Practical Reel 3: hollow blocks for a room. The owner's story shape: hook, problem, solution, problem, solution, what-if problem, solution, then the finished house.
Taglish; figures, numbers, units and operations in English. Run from Measure-The-World. Writes episodes/PRACTICAL-03-Hollow-Blocks/SCRIPT.txt."""
import math,re,json
from script_v3 import FIL
up=lambda x:math.ceil(round(x,6))
net=2*(4+3)*2.4-.8*2.05-1.4*1.1      # same room, door and window as the tiles and paint Reels
each=1/(.4*.2);need=net*each
assert round(net,2)==30.42 and round(each,6)==12.5 and round(need,2)==380.25 and up(need)==381
assert up(need*1.05)==400 and round(12*each,6)==150 and 400-150==250
S=[("HOOK","[serious] Magpapatayo ka ng kuwarto? Huwag muna! [firmly] Baka kulang ka ng two hundred fifty hollow blocks.","A few hollow blocks are drawn in lines. A red stop mark lands and the number 250 fills the screen.","KULANG NG 250?"),
("PROBLEM 1","[confidently] Four meters by three meters ang kuwarto mo. Twelve square meters. Kaya one hundred fifty hollow blocks ang binili mo. [firmly] Mali!","The floor lights up as 12 m² and 150 blocks land beside it. Red cross.","12 m² × 12.5 = 150? ✕"),
("SOLUTION 1","[confidently] Sahig ang twelve square meters. Pader ang itatayo! Paikot, fourteen meters. Times two point four meters na taas, minus ang pinto at bintana: mga thirty square meters. Twelve point five blocks bawat square meter: three hundred eighty-one hollow blocks.","The four walls fold out into one strip and the door and window are cut out. Blocks then fill it row by row while the counter climbs to 381.","33.6 − pinto at bintana = 30.42 m² | 30.42 × 12.5 = 380.25 → 381 ✓"),
("PROBLEM 2","[serious] Three hundred eighty-one na ang binili mo. Pero kulang pa rin! May mababasag, at may puputulin sa kanto.","One block cracks as it lands. Another is cut in half at the corner.","381, kulang pa rin? ✕"),
("SOLUTION 2","[confidently] Plus five percent: four hundred hollow blocks!","Extra blocks drop on the pile and the counter stops at 400.","381 + 5% = 400 ✓"),
("WHAT IF","[curious] Paano kung lumindol, at four-inch na blocks at manipis na bakal ang ginamit mo? [serious] Sa actual test, gumuho ang ganitong bahay!","The drawn house shakes. Cracks run along the joints and the walls fall.","PAANO KUNG LUMINDOL? | Small: Imai et al., 15WCEE (2012)"),
("SOLUTION 3","[confidently] Six-inch na hollow blocks ang gamitin. Ten millimeter na bakal: patayo, bawat forty centimeters. Pahiga, bawat sixty centimeters. At magpagawa ng plano sa engineer.","A see-through wall shows the steel bars sliding in, upright and across, with their spacing. Green check.","6-INCH ✓ | 10 mm: 40 cm patayo, 60 cm pahiga ✓"),
("THE HOUSE","[warmly] At ito na, ang bahay na gusto mo! Sakto ang hollow blocks, at tama ang bakal. Gaano kalaki ang kuwarto mo? I-comment ang haba, lapad, at taas. Kuwentahin natin!","No voice at first: the walls rise block by block, then plaster, roof, paint and furniture, until the lights come on in a finished, realistic house.","30.42 m² | 400 BLOCKS | ARKI-BOY")]
SRC=[("12.5 blocks for each square meter","Arithmetic: one block face is 40 × 20 cm, or 0.08 sq m, and 1 ÷ 0.08 = 12.5. The AEDO Construction estimating page gives the same figure.","https://aedoconstruction.com/blog/chb-quantity-estimator-philippines/","For 40 × 20 cm blocks, joints included. One room only: inside walls of the house, columns and beams are not counted."),
("Plus 5 percent for waste and breakage","CMHA (US concrete masonry association) TEK 04-02A: a 5 percent allowance for waste and breakage. AEDO: 5% for a regular wall, 8 to 10% with many corners or cuts.","https://www.cmha.org/resource/tek-04-02a/","A rule of thumb. Weak blocks or a complicated plan need more."),
("A house of 4-inch blocks with thin bars collapsed in a real shaking test","15th World Conference on Earthquake Engineering, paper 0832 (2012): Model B, 4-inch blocks with 6 mm bars, collapsed completely; Model A, 6-inch blocks with 10 mm bars, survived strong shaking with minor damage.","https://wcee.nicee.org/wcee/article/WCEE2012_0832.pdf","Two full-size test houses, repeated very strong shaking. Block size and bars were not the only differences between them."),
("6-inch blocks; 10 mm bars every 40 cm upright and every 60 cm across","Rappler on the PHIVOLCS and JICA house checklist, and the same test paper (Model A).","https://www.rappler.com/moveph/50984-checklist-earthquake-ready-house/","General guidance for small houses of hollow blocks, not a design. The script tells people to have an engineer make the plan.")]
T="\n\n".join(s[1] for s in S);P=re.sub(r'\[.*?\] ?','',T)
assert not re.findall(FIL,P.lower()),re.findall(FIL,P.lower())
if __name__=='__main__':
    vg=len(re.findall('[aeiou]+',P.lower()));cuts=json.load(open('episodes/PRACTICAL-01-Floor-Tiles/narration/full-ramon-v4-cuts.json'));rate=sum(len(re.findall('[aeiou]+',c[0].lower())) for c in cuts)/cuts[-1][2]
    o=["ARKI-BOY: HOLLOW BLOCKS REEL, SCRIPT","Ilang hollow blocks ang kailangan sa kuwarto mo?","Hook > Problem > Solution > Problem > Solution > What if > Solution > The house you wanted","","Status: APPROVED 2026-12-29 and recorded. Voice: Ramon - Steady and Heartfelt.",""]
    for i,(k,v,vis,tx) in enumerate(S,1):o+=["="*50,f"{i}. {k}","="*50,"Narration: "+re.sub(r'\[.*?\] ?','',v),"Visual: "+vis,"Text on screen: "+tx,""]
    o+=["="*50,"SOURCES (opened and read on 2026-12-29)","="*50]
    for i,(c,w,u,x) in enumerate(SRC,1):o+=[f"{i}. {c}","   "+w,"   "+u,"   Limit: "+x,""]
    open('episodes/PRACTICAL-03-Hollow-Blocks/SCRIPT.txt','w',encoding='utf-8-sig').write("\n".join(o))
    print(len(T),'characters; voice about',round(vg/rate),"s at Ramon's pace");print(T)
