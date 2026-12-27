"""Practical test Reel: floor tiles. Checks the sums and writes the script. Run from Measure-The-World."""
import math,re
up=lambda x:math.ceil(round(x,6))
A=4*3; n=A/.4**2
assert A==12 and round(.4*.4,2)==.16 and round(n,6)==75 and up(n*1.1)==83 and 83-12==71 and up(83/6)==14 and 14*6==84
assert round(3/.4,2)==7.5 and round(4/.4,6)==10 and up(n*1.15)==87
assert up(A/.36*1.1)==37 and up(37/4)==10
RATE=3.56 # syllables per second, pauses included, measured on finished EP01 to EP10
secs=lambda s:len(re.findall(r"[aeiou]",s.lower()))/RATE
S=[
("HOOK","",
 "Four by three meters na kuwarto. Ilang tiles ang kailangan? Kung labindalawa ang sagot mo, kulang ka ng pitumpu't isa!",
 "An empty room drops in. Twelve tiles land on the floor and cover only a small corner. A red X appears, and the counter jumps from 12 to 83.",
 "12 TILES? ✕"),
("SAHIG","SUKAT NG SAHIG",
 "Sukatin muna ang sahig. Haba, apat na metro. Lapad, tatlo. Apat times tatlo: labindalawang square meters.",
 "A tape runs along each side. The floor fills with twelve one-metre squares, counted one by one.",
 "4 m × 3 m = 12 m²"),
("TILE","SUKAT NG TILE",
 "Ngayon, ang tile. Forty by forty centimeters. Gawin munang metro: zero point four times zero point four. Zero point one six square meter lang bawat isa!",
 "One tile lifts up beside a one-metre square. Its labels flip from 40 cm to 0.4 m.",
 "0.4 m × 0.4 m = 0.16 m²"),
("HATIIN","ILANG TILES?",
 "Hatiin ang sahig sa sukat ng tile. Twelve divided by zero point one six: pitumpu't lima!",
 "The one-metre squares fade. Tiles sweep across the floor, row by row, as the counter climbs to 75.",
 "12 ÷ 0.16 = 75"),
("PUTOL","MAY PUPUTULIN",
 "Pero huwag munang bumili ng pitumpu't lima! Sa lapad na tatlong metro, pito't kalahating tile ang kasya. May puputulin, at may puwedeng mabasag.",
 "Top view. Seven full tiles fit, and the eighth is cut in half at the wall. One tile cracks, leaving a red gap.",
 "3 m ÷ 0.4 m = 7.5"),
("DAGDAG","DAGDAG NA 10%",
 "Kaya magdagdag ng mga sampung porsiyento: walumpu't tatlong tiles! Kung diagonal ang latag, mga labinlimang porsiyento.",
 "Eight spare tiles slide onto a stack. The floor pattern turns diagonal, and the stack grows a little.",
 "75 + 10% = 83 · DIAGONAL: +15%"),
("KAHON","ILANG KAHON?",
 "Kung anim ang laman ng kahon: eighty-three divided by six. Labing-apat na kahon! Laging pataas ang bilang.",
 "Tiles pack into boxes of six. The fourteenth box is almost full. A green check appears.",
 "83 ÷ 6 = 13.8 → 14 KAHON"),
("BATCH","SABAY-SABAY BILHIN",
 "Bilhin nang sabay-sabay, at tingnan kung pareho ang batch number. Baka magkaiba ang kulay!",
 "Two boxes open. Their batch labels differ, and one tile is slightly darker. Swapped for a matching box.",
 "PAREHONG BATCH ✓"),
("LISTAHAN","",
 "I-save mo ito bago pumunta sa tindahan. Gaano kalaki ang kuwarto mo? I-comment ang haba at lapad. Kuwentahin natin!",
 "The finished floor turns slowly behind a summary card. The card holds for two extra seconds so people can save it.",
 "Summary card (below) · KUWENTAHIN NATIN!"),
]
CARD=[("Sahig","4 × 3 m = 12 m²"),("Isang tile (40 × 40 cm)","0.16 m²"),("Eksaktong bilang","75"),("May dagdag na 10%","83"),("Kahon (6 piraso)","14"),("Kung 60 × 60 cm","37 tiles, 10 kahon (4 piraso)")]
F=[("Tile counts, spare tiles and boxes","Arithmetic, recomputed by tools/practical01.py. Grout lines are ignored, which makes the count slightly safe.",""),
("About 10% extra is common advice","Porcelain Superstore, What is batching; also other retailers","https://help.porcelainsuperstore.co.uk/hc/en-gb/articles/30878419777821-What-is-batching"),
("About 15% extra for a diagonal layout (some say 15 to 20%)","Tile Mountain and similar retailer guides","https://www.tilemountain.co.uk/blog/how-many-tiles-do-i-need/"),
("Colour can shift between production batches","Jacobsen, Why are tiles batched?","https://connect.jacobsen.co.nz/knowledge/why-are-tiles-batched"),
("40 × 40 cm tiles come in boxes of 6","Wilcon listing","https://shop.wilcon.com.ph/glossy-floor-tile-0059.html"),
("60 × 60 cm tiles come in boxes of 4","Wilcon listing","https://shop.wilcon.com.ph/polished-porcelain-floor-tile-0041.html")]
B="="*50; o=["ANONG SUKAT: TEST REEL SCRIPT","Ilang tiles ang kailangan sa kuwarto mo?",""]; t=0; ch=0
for i,(k,title,nar,vis,txt) in enumerate(S,1):
    d=secs(nar)+(2 if k=="LISTAHAN" else 0); ch+=len(nar)
    o+=[B,f"{i}. {k} ({t:.0f} to {t+d:.0f} s)",B]+([f"Section title: {title}"] if title else [])+[f"Narration: {nar}",f"Visual: {vis}",f"Text on screen: {txt}",""]; t+=d
o+=[B,"SUMMARY CARD",B]+[f"{a}: {b}" for a,b in CARD]+["",B,"FACEBOOK CAPTION",B,
"Kung 12 square meters ang kuwarto mo, 12 tiles ba ang kailangan? Hindi!","",
"✅ Sukatin ang haba at lapad sa metro","✅ Hatiin sa sukat ng isang tile","✅ Magdagdag ng mga 10% para sa putol at basag","✅ Hatiin sa laman ng kahon, tapos i-round up","",
"I-save mo ito bago pumunta sa tindahan. Gaano kalaki ang kuwarto mo? I-comment ang haba at lapad, at kuwentahin natin!","",
"#AnongSukat #TilesPH #BahayTips #HomeRenovationPH #FloorTiles #MathTagalog #TipidTips #KuwentahinNatin","",
B,"FACTS AND SOURCES",B]+[f"- {a}: {b} {c}".rstrip() for a,b,c in F]+[
"Checked through search extracts; the full pages could not be opened. Box contents vary by brand, so check the box in the store.",""]
open("episodes/PRACTICAL-01-Floor-Tiles/SCRIPT.txt","w",encoding="utf-8-sig").write("\n".join(o))
print(f"{t:.1f} s, {ch+2*(len(S)-1)} characters")
print("\n\n".join(s[2] for s in S))
