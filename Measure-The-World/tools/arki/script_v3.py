"""Floor tiles Reel, version 3 script for the voice Ramon: Taglish, with English only for figures, numbers, units and operations. A source for every claim. Run from Measure-The-World. Writes SCRIPT-ArkiBoy-v3.txt."""
import math,re
up=lambda x:math.ceil(round(x,6))
A=4*3;n=A/.4**2
assert A==12 and round(.4*.4,2)==.16 and round(n,6)==75 and round(3/.4,2)==7.5 and up(n*1.10)==83 and 83-12==71
assert up(n*1.15)==87 and up(n*1.20)==90 and up(83/6)==14 and 14*6==84
S=[
("HOOK","","[confidently] Four meters by three meters na kuwarto. [curious] Ilang tiles ang kailangan? [firmly] Kung twelve ang sagot mo, kulang ka ng seventy-one tiles.",
 "The room is drawn in lines. Twelve tiles cover one corner, a red cross appears, and the counter runs from 12 to 83.","12 TILES? ✕","Calculation: 83 - 12 = 71"),
("FLOOR AREA","SUKAT NG SAHIG","[confidently] Sukatin muna ang sahig. Haba: four meters. Lapad: three meters. Four times three: twelve square meters.",
 "Dimension lines run along both sides, then twelve one-metre squares fill the floor.","4 m × 3 m = 12 m²","Calculation"),
("TILE AREA","SUKAT NG TILE","Ngayon, ang tile. Forty by forty centimeters. I-convert sa meters: zero point four times zero point four. Zero point one six square meter lang bawat tile.",
 "One tile beside a one-metre square. The labels change from 40 cm to 0.4 m.","0.4 m × 0.4 m = 0.16 m²","Calculation"),
("HOW MANY","ILANG TILES?","I-divide ang sukat ng sahig sa sukat ng tile. Twelve divided by zero point one six: seventy-five tiles.",
 "Tiles sweep across the floor, row by row, as the counter climbs to 75.","12 ÷ 0.16 = 75","Calculation. Grout lines are ignored; with a 3 mm line the exact figure is 73.9, so 75 is on the safe side"),
("CUTS","MAY PUPUTULIN","[firmly] Pero HUWAG munang bumili ng seventy-five. Sa lapad na three meters, seven and a half tiles ang kasya. May puputulin, at may puwedeng mabasag.",
 "Top view. Seven full tiles fit and the eighth is cut at the wall. One tile cracks.","3 m ÷ 0.4 m = 7.5","Calculation"),
("EXTRA","MAGDAGDAG","[confidently] Ayon sa mga pag-aaral, two point five to eight percent ng tiles ang karaniwang nasasayang sa construction. Kaya ang karaniwang payo, plus ten percent: eighty-three tiles. Kung diagonal, fifteen to twenty percent.",
 "Five bars, one for each place studied, stay under a line at 10%. Then the counter moves from 75 to 83. A small diagonal layout shows 87 to 90.","SAYANG: 2.5% to 8% | +10% = 83 tiles | DIAGONAL: 15% to 20%","Sources 1, 2, 3"),
("BOXES","ILANG BOXES?","Kung six tiles ang laman ng box: eighty-three divided by six. Fourteen boxes. Laging i-round up.",
 "Tiles drop into boxes of six. The fourteenth box closes.","83 ÷ 6 = 13.8 → 14 boxes","Calculation. Six in a box: source 4"),
("LABEL","TINGNAN ANG BOX","[firmly] Bilhin nang sabay-sabay, at pareho dapat ang batch number. Baka magkaiba ang kulay. Hanapin din ang PS mark o ICC sticker. Kailangan iyan, ayon sa DTI.",
 "A box turns to show its label: size, number of tiles, batch number. A plain round stamp marks where to look for the PS mark or ICC sticker (we do not redraw the official marks).","BATCH NO. ✓  PS MARK / ICC STICKER ✓","Sources 5, 6"),
("LIST","ANG LISTAHAN","[warmly] I-save mo ito bago pumunta sa tindahan. Gaano kalaki ang kuwarto mo? I-comment ang haba at lapad. Kuwentahin natin!",
 "The drawing becomes a real room. The list stays on screen.","12 m² | 75 tiles | +10% = 83 tiles | 14 boxes","Calculation"),
]
SRC=[
("Measured tile waste","Average tile waste on site: USA 6.5%, UK 5.0%, Brazil 8.0%, Seoul 2.5%, Hong Kong 6.3%. Table A in Mehmet Baytan, Origins and Magnitude of Waste in the Turkish Construction Industry, METU, 2007, taken from Chen et al., 2002.","https://open.metu.edu.tr/bitstream/handle/11511/16839/index.pdf","Read the thesis, not the 2002 paper it quotes. Older figures, and none are from the Philippines."),
("10% extra; up to 20% for diagonal","Bob Vila: 10 percent more than calculated, up to 20 percent for a diagonal or herringbone pattern.","https://www.bobvila.com/articles/how-much-tile-do-i-need/","Trade advice, not a law or a standard."),
("10% extra; 15% for diagonal","cle tile: 10% more, 15% for diagonal layouts (another part of the same page says up to 25%).","https://www.cletile.com/blogs/cle-education/how-much-extra-tile-to-buy","Trade advice. For comparison, Wilcon recommends at least 7%."),
("Six 40 x 40 cm tiles in a box","Wilcon product page: size 40x40cm, packaging 6 pc/box, and at least 7% extra recommended.","https://shop.wilcon.com.ph/outdoor-floor-tile-283700000005.html","One product. Other brands can differ, so the script says 'kung'."),
("Same batch, same colour","Marazzi: slight variations in shade are normal from one production run to the next; buy the same shade.","https://www.marazziusa.com/consumer-assets/faqs","Manufacturer's guidance."),
("PS mark or ICC sticker; batch number and number of tiles on the box","DTI Department Administrative Order 20-09, series of 2020: Rule 10 lists the box markings; Rule 25.8 says only tiles bearing a valid PS Mark or ICC Sticker shall be distributed in the local market. Ceramic tiles are on the current BPS mandatory list.","https://bps.dti.gov.ph/product-certification/list-of-products-under-mandatory-certification","Read the full order. Later circulars (MC 21-02, 21-12, 21-29, 22-01) are listed by BPS but were not opened."),
]
T="\n\n".join(s[2] for s in S);P=re.sub(r'\[.*?\] ?','',T)
FIL=r"\b(isa|isang|dalawa|tatlo|tatlong|apat|lima|limang|anim|pito|pito't|walo|siyam|sampu|sampung|labin\w*|labing\w*|\w+mpu't|\w+mpung|metro|sentimetro|porsiyento|kuwadrado)\b"
assert not re.findall(FIL,P.lower()),re.findall(FIL,P.lower())
if __name__=='__main__':
    o=["ARKI-BOY: FLOOR TILES REEL, VERSION 3 SCRIPT","Ilang tiles ang kailangan sa kuwarto mo?","","Voice: Ramon - Steady and Heartfelt, chosen by the owner on 2026-12-27. Taglish; figures, numbers, units and operations in English.",""]
    for i,(k,t,v,vis,tx,src) in enumerate(S,1):
        o+=["="*50,f"{i}. {k}","="*50]+([f"Section title: {t}"] if t else [])+["Narration: "+re.sub(r'\[.*?\] ?','',v),"Visual: "+vis,"Text on screen: "+tx,"Basis: "+src,""]
    o+=["="*50,"SOURCES (opened and read on 2026-12-27)","="*50]
    for i,(c,w,u,x) in enumerate(SRC,1):o+=[f"{i}. {c}","   "+w,"   "+u,"   Limit: "+x,""]
    open('episodes/PRACTICAL-01-Floor-Tiles/SCRIPT-ArkiBoy-v3.txt','w',encoding='utf-8-sig').write("\n".join(o))
    print(len(T),'characters with tags,',len(re.findall('[aeiou]+',P.lower())),'vowel groups');print(T)
