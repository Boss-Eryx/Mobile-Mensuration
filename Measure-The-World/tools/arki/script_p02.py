"""Practical Reel 2: paint for a room. The owner's story shape: hook, problem, solution, problem, solution, what-if problem, solution, then the finished house.
Taglish; figures, numbers, units and operations in English. Run from Measure-The-World. Writes episodes/PRACTICAL-02-Room-Paint/SCRIPT.txt."""
import math,re,json
from script_v3 import FIL
up=lambda x:math.ceil(round(x,6))
per=2*(4+3);wall=per*2.4;net=wall-.8*2.05-1.4*1.1     # same room, door and window as the tiles Reel
assert per==14 and round(wall,1)==33.6 and round(net,1)==30.4
pr=net/25*4;tc=2*net/30*4                              # low end of the maker's coverage, so the answer is on the safe side
assert up(pr)==5 and up(tc)==9 and 5+9==14 and 14-4==10
S=[("HOOK","[serious] Magpipintura ka ng kuwarto? Huwag muna! [firmly] Baka kulang ka ng ten liters.","Paint cans are drawn in lines. A red stop mark lands and '10 L' fills the screen.","KULANG NG 10 LITERS?"),
("PROBLEM 1","[confidently] Four meters by three meters ang kuwarto mo. Twelve square meters. Kaya one can lang ang binili mo, four liters. [firmly] Mali!","The floor lights up as 12 m² and one can lands beside it. Red cross.","12 m² = 1 can? ✕"),
("SOLUTION 1","[confidently] Sahig ang twelve square meters. Pader ang pipinturahan! Paikot ng kuwarto, fourteen meters. Times two point four meters na taas: thirty-three point six square meters. Minus ang pinto at bintana: mga thirty square meters.","The four walls fold out flat into one long strip, 14 m by 2.4 m. The door and window are cut out.","14 × 2.4 = 33.6 m² | − pinto at bintana = 30.4 m² ✓"),
("PROBLEM 2","[serious] Kaya ng one can ang mga thirty square meters. Pero kulang pa rin! One coat pa lang iyan.","One can rolls across the strip, but the gray wall still shows through.","1 coat lang? ✕"),
("SOLUTION 2","[confidently] Sa bagong pader: one coat ng primer, plus two coats ng pintura. Five liters ng primer, nine liters ng pintura. Fourteen liters lahat!","Three layers slide onto the wall one after another. The cans line up: 5 L and 9 L.","PRIMER 5 L + PINTURA 9 L = 14 L ✓ | Small: 30.4 ÷ 25 × 4 = 4.9 → 5 | 30.4 × 2 ÷ 30 × 4 = 8.1 → 9"),
("WHAT IF","[curious] Paano kung bago pa ang semento, at pininturahan mo agad? [serious] Puwedeng bumula at matuklap ang pintura!","The fresh wall is dark and damp. Paint goes on, bubbles rise, and a strip peels off.","PAANO KUNG BASA PA ANG PADER?"),
("SOLUTION 3","[confidently] Patuyuin muna nang fourteen to twenty-eight days. Dapat malinis at tuyo ang pader bago magpintura.","A calendar runs from day 1 to day 28 while the wall turns from dark to light gray. Green check.","14 TO 28 DAYS ✓ | MALINIS AT TUYO ✓"),
("THE HOUSE","[warmly] At ito na, ang bahay na gusto mo! Sakto ang pintura, at ikaw ang pumili ng kulay. Anong kulay ang gusto mo? I-comment pati ang haba, lapad, at taas ng kuwarto. Kuwentahin natin!","No voice at first: walls, roof, paint and furniture build up from the drawing, then the lights come on in a finished, realistic house. The walls change through several colours.","5 L PRIMER | 9 L PINTURA | ARKI-BOY")]
SRC=[("One 4-liter can covers about 25 to 30 sq m as primer and 30 to 35 sq m as topcoat, for each coat","Boysen, Permacoat Latex product page, Theoretical Coverage. Read in full on 2026-12-28.","https://www.boysen.com.ph/products/boysen-permacoat-latex","One product, and a theoretical figure. Rough walls need more. The script uses the low end and names no brand."),
("New concrete: one primer coat, then a 2nd and 3rd coat of paint","Same page, painting schedule for new concrete.","https://www.boysen.com.ph/products/boysen-permacoat-latex","Repainting an old wall can need less."),
("Let new concrete dry 14 to 28 days; the wall must be clean and dry","Same page: 14-28 days under normal weather conditions. A neutralizer is not needed if the concrete has cured for more than 28 days.","https://www.boysen.com.ph/products/boysen-permacoat-latex","If painting before 28 days, follow the maker's advice on the neutralizer. Rainy weather can take longer."),
("Paint on a damp wall can bubble and peel","Bob Vila (read): trapped moisture makes water-filled bubbles in paint. Benjamin Moore lists painting a damp surface as a cause of blistering; Sherwin-Williams links moisture and new cement to blistering and peeling.","https://www.bobvila.com/articles/paint-bubbling/","The Benjamin Moore and Sherwin-Williams pages were seen only as search extracts, so the script says 'puwedeng'.")]
T="\n\n".join(s[1] for s in S);P=re.sub(r'\[.*?\] ?','',T)
assert not re.findall(FIL,P.lower()),re.findall(FIL,P.lower())
if __name__=='__main__':
    vg=len(re.findall('[aeiou]+',P.lower()));cuts=json.load(open('episodes/PRACTICAL-01-Floor-Tiles/narration/full-ramon-cuts.json'));rate=sum(len(re.findall('[aeiou]+',c[0].lower())) for c in cuts)/cuts[-1][2]
    o=["ARKI-BOY: ROOM PAINT REEL, SCRIPT","Ilang litro ng pintura ang kailangan sa kuwarto mo?","Hook > Problem > Solution > Problem > Solution > What if > Solution > The house you wanted","","Status: APPROVED by the owner on 2026-12-28 and recorded. Voice: Ramon - Steady and Heartfelt.",""]
    for i,(k,v,vis,tx) in enumerate(S,1):o+=["="*50,f"{i}. {k}","="*50,"Narration: "+re.sub(r'\[.*?\] ?','',v),"Visual: "+vis,"Text on screen: "+tx,""]
    o+=["="*50,"SOURCES","="*50]
    for i,(c,w,u,x) in enumerate(SRC,1):o+=[f"{i}. {c}","   "+w,"   "+u,"   Limit: "+x,""]
    open('episodes/PRACTICAL-02-Room-Paint/SCRIPT.txt','w',encoding='utf-8-sig').write("\n".join(o))
    print(len(T),'characters; voice about',round(vg/rate),"s at Ramon's pace; primer",round(pr,2),'L, topcoat',round(tc,2),'L');print(T)
