# Content for Batch 1. Numbers are spelled as spoken so the voice engine reads them correctly.
# scene = (narration, environment + action, on-screen text, sound)
CDC=("CDC, Measuring Children's Height and Weight","https://cdc.gov/bmi/child-teen-calculator/measure-child-height-weight.html")
PMC=("Study on daily spinal height change (2020), PMC7462995","https://pmc.ncbi.nlm.nih.gov/articles/PMC7462995")
NBS=("NBS Misc. Publication 247 (NIST archive)","https://nvlpubs.nist.gov/nistpubs/Legacy/MP/nbsmiscellaneouspub247.pdf")
YARD=("Wikipedia, International yard and pound (secondary)","https://en.wikipedia.org/wiki/International_yard_and_pound")
MCO=("NASA, Mars Climate Orbiter Mishap Board Phase I Report (1999)","https://llis.nasa.gov/llis_lib/pdf/1009464main1_0641-mr.pdf")
LIT=("NIST Handbook 133, Appendix E","https://www.nist.gov/document/2026-hb-133-appendix-e")
USGS=("USGS, Water Density","https://www.usgs.gov/water-science-school/science/water-density")
HB44=("NIST Handbook 44 (2026), Appendix C","https://www.nist.gov/document/2026-nist-handbook-44-appendix-c")
MOON=("NASA, Moon Fact Sheet","https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html")
SCIAM=("Scientific American, Why is a minute divided into 60 seconds","https://scientificamerican.com/article/experts-time-division-days-hours-minutes")
BIPM=("BIPM, SI base unit: second","https://www.bipm.org/en/si-base-units/second")
CALC=("Arithmetic, recomputed by tools/build.py","")
STD=("Standard physics; no source page retrieved yet","")
EPS={
1:dict(topic="Mas matangkad ka sa umaga",scenes=[
("Alam mo bang mas matangkad ka sa umaga kaysa sa gabi? Totoo iyan!","Bedroom, sunrise to night. A plain, faceless height marker (simple silhouette) on a wall chart drops slightly as the sky darkens. Punch-in on the gap.","UMAGA vs GABI","Rooster, then crickets"),
("Tara, sukatin natin ang tunay mong tangkad! Sentimetro ang gamit natin: isandaang sentimetro sa isang metro.","A giant tape measure unrolls and stands up as a 1 m pole.","100 cm = 1 m","Tape zip, sparkle"),
("Hubarin ang sapatos. Tumayo sa matigas na sahig, likod sa pader, diretso ang tingin. Ilapat ang patag na bagay sa ulo, markahan, saka sukatin.","Classroom wall. Four quick steps, each ticked off. Shoes slide away; a book lands flat on top of the silhouette; a pencil marks the wall.","1 Walang sapatos / 2 Likod sa pader / 3 Diretso ang tingin / 4 Markahan","Pop per step, pencil scratch"),
("Bakit lumiliit sa gabi? May mga disc sa pagitan ng buto ng gulugod. Buong araw, nababawasan sila ng likido. Puwedeng umabot sa halos dalawang sentimetro!","Friendly cutaway spine. Discs flatten slowly while a clock spins. Label: exaggerated illustration.","HANGGANG HALOS 2 cm","Slow squish, clock ticks"),
("Pagtulog mo, bumabalik ito! Kaya sa pagbantay ng paglaki, sumukat sa parehong oras.","Moon crosses the window, discs refill. Family growth chart fills in with dates, all marked 7:00 AM.","PAREHONG ORAS","Soft chime"),
("Ikaw, ilang sentimetro ka? I-comment na! Explore. Discover. Be amazed!","Empty height chart with a blinking marker; arrow points down to comments. End card.","Ilang cm ka?","Brand signature")],
facts=[("Height is lowest in the evening; loss can reach almost 2 cm (about 1% of height) and recovers overnight",PMC,"VERIFIED (estimate; varies by person, small studies)"),("Spinal discs lose fluid during the day",PMC,"VERIFIED"),("Remove shoes, use firm flooring, stand against a wall",CDC,"VERIFIED (guide is for children)"),("100 cm = 1 m",CALC,"VERIFIED (exact)")],
myth="'Growing taller overnight' is recovery of the day's loss, not permanent growth."),
2:dict(topic="Ang mamahaling pagkakamali sa unit",scenes=[
("Isang pagkakamali sa unit, nawala ang isang spacecraft sa Mars!","Space. A small orbiter glides toward Mars, then dips too low. Freeze and question marks.","MALING UNIT?!","Radio static, record scratch"),
("Pero bakit nga ba may sentimetro at may inches? Dalawang sistema iyan: metric at imperial!","Two workshop doors, blue METRIC and orange IMPERIAL. Both swing open to show their rulers.","METRIC | IMPERIAL","Two door creaks, sparkle"),
("Tingnan ang ruler. Ang isang inch ay eksaktong two point five four na sentimetro. Kaya ang isang foot ay thirty point four eight na sentimetro!","Giant two-sided ruler, true proportions. One-inch block slides over to 2.54 cm, then 12 blocks to 30.48.","1 in = 2.54 cm (EXACT) / 1 ft = 30.48 cm","Click per block"),
("Anim na bansa ang nagkasundo sa iisang sukat noong nineteen fifty-nine. Kaya ang inch sa Amerika at sa Britain, parehong-pareho na!","Table with six flags: Australia, Canada, New Zealand, South Africa, UK, US. A single golden ruler drops in.","1959 / 6 BANSA","Gavel, cheer"),
("At iyong spacecraft? Mars Climate Orbiter ng NASA. Hindi na-convert sa metric ang datos!","Mission control. One screen says pound-seconds, the other newton-seconds. A red mismatch sign flashes.","lbf·s ≠ N·s","Alarm, soft trombone"),
("Ilang inches ang TV ninyo? I-convert at i-comment! Explore. Discover. Be amazed!","A tape measure stretches diagonally across a TV. End card.","inches x 2.54 = cm","Brand signature")],
facts=[("1 inch = 2.54 cm exactly",NBS,"VERIFIED (exact)"),("1 ft = 12 x 2.54 = 30.48 cm",CALC,"VERIFIED (exact)"),("Six nations agreed on one yard and pound in 1959",YARD,"VERIFIED (secondary source; confirm against NBS notice)"),("Mars Climate Orbiter was lost after thruster data in pound-seconds was not converted to newton-seconds",MCO,"VERIFIED")],
myth="The orbiter error involved force units, not inches, so Scene 5 shows lbf·s and N·s. The US system is formally 'US customary'; 'imperial' is the everyday name."),
3:dict(topic="Ang litrong kasya sa maliit na kahon",scenes=[
("Kasya kaya ang isang litrong tubig sa ganito kaliit na kahon?","Kitchen laboratory. Tall 1 L bottle beside a small clear cube.","1 LITRO?","Water slosh, drum hit"),
("Una, ano ang litro? Ito ay sukat ng volume: kung gaano kalaking espasyo ang sakop ng isang bagay.","Water pours from the tap and changes shape between containers at a constant level of 1 L.","VOLUME = espasyong sakop","Splash, sparkle"),
("Sampung sentimetro ang haba, lapad, at taas ng kahon. Ibuhos ang isang litro. Saktong-sakto! Isang libong mililitro iyan!","Ruler checks each edge of the cube. Pour until level with the brim. Cube splits into 1,000 tiny cubes.","10 x 10 x 10 cm = 1,000 cm³ = 1 L = 1,000 mL","Pour, ding, tiny pops"),
("Mas nakakamangha: ang isang litrong tubig ay halos isang kilo! At ang isang mililitro? Halos isang gramo lang!","Balance scale: 1 L of water against a 1 kg weight, level. Then one tiny cube against 1 g.","1 L tubig ≈ 1 kg / 1 mL ≈ 1 g","Scale clink, wow"),
("Kaya ang limang galong tubig ay mga labing-siyam na kilo! Kaya pala ang bigat buhatin!","Filipino home. A water jug lands on a scale and the needle swings to 19 kg (container weight not included).","5 US gal ≈ 19 L ≈ 19 kg","Strain, wobble"),
("Ilang baso ninyo ang isang litro? Subukan at i-comment! Explore. Discover. Be amazed!","Mismatched glasses line up beside a 1 L bottle. End card.","Ilang baso?","Brand signature")],
facts=[("1 L = 1 dm³ = 1,000 cm³ = 1,000 mL",LIT,"VERIFIED (exact)"),("Water is about 1 g per cm³, so 1 L is about 1 kg",USGS,"VERIFIED (approximate; varies with temperature)"),("5 US gallons = 18.93 L, about 19 kg of water",CALC,"VERIFIED (approximate; water only)")],
myth="1 L = 1 kg holds for water, not every liquid. Cooking oil is lighter."),
4:dict(topic="Gumaan ka ba talaga sa Buwan?",scenes=[
("Sa Buwan, ang animnapung kilong tao, parang sampung kilo lang!","Lunar surface. An empty space suit marked 60 kg on a scale reading 10.","60 kg → parang 10 kg?","Boing, low-gravity whoosh"),
("Paano nangyari iyon? Ang mass ay dami ng matter sa iyo. Ang weight ay hila ng gravity. Magkaiba sila!","Split card: a block filled with dots (mass), arrow pulling down (weight).","MASS ≠ WEIGHT","Bounce, sparkle"),
("Kilo at pound, parehong panukat ng mass. Ang isang kilo ay mga two point two pounds. Kaya ang sampung kilong bigas, mga twenty-two pounds!","Philippine market stall. 1 kg balances 2.2 one-pound blocks. Then a 10 kg rice sack, counter runs to 22.","1 kg ≈ 2.2 lb / 10 kg ≈ 22 lb","Scale clink, counter"),
("Sa Buwan, one-sixth lang ang gravity ng Earth. Gagaan ang weight mo, pero ang mass mo, animnapung kilo pa rin! Walang nabawas!","Split screen Earth and Moon. Weight arrow shrinks to one-sixth; dot count stays the same.","GRAVITY 1/6 / MASS: 60 kg pa rin","Arrow shrink, confident ding"),
("Kaya tingnan lagi ang unit! Ang fifty pounds na maleta ay mga dalawampu't tatlong kilo.","Airport check-in. Display shows 50, then the unit 'lb' appears and converts to 23 kg.","50 lb ≈ 23 kg","Airport chime"),
("Ilang pounds ang bag mo? I-convert at i-comment! Explore. Discover. Be amazed!","An overstuffed school bag drops on a scale. End card.","kg x 2.2 ≈ lb","Brand signature")],
facts=[("1 lb = 0.45359237 kg exactly; 1 kg = 2.204623 lb",HB44,"VERIFIED"),("Moon surface gravity is 1.62 m/s², about one-sixth of Earth's",MOON,"VERIFIED"),("60 / 6 = 10; 10 kg = 22.0 lb; 50 lb = 22.7 kg",CALC,"VERIFIED (rounded)"),("Mass does not change with location; weight does",("NASA, Mass vs. Weight Introduction","https://www.nasa.gov/wp-content/uploads/2011/10/591747main_mvw_intro.pdf"),"VERIFIED (search extract)")],
myth="A scale marked in kg reads weight and assumes Earth gravity. The closing question asks about a bag, not body weight, to avoid body shaming."),
5:dict(topic="Ang lihim ng numerong 60",scenes=[
("Bakit animnapung segundo ang isang minuto? Bakit hindi isandaan?","Inside a giant clock. The second hand tries to pass 60 to reach 100 and bounces back.","60? BAKIT HINDI 100?","Loud tick, boing"),
("Lipad tayo sa sinaunang Mesopotamia! Animnapu ang batayan ng bilang ng mga Sumerian at Babylonian.","Clock hands spin into a time portal. Camera lands by a ziggurat; clay tablets show cuneiform numerals.","BASE 60","Time whoosh, sparkle"),
("Ang animnapung bato, mahahati sa dalawa, tatlo, apat, lima, at anim. Walang sobra! Ang isandaan? May sobra sa tatlo at anim!","60 stones regroup neatly for each divisor. Then 100 stones: leftovers roll away.","60 ÷ 2, 3, 4, 5, 6 ✓ / 100 ÷ 3, 6 ✗","Stone clacks, rolling stone"),
("Walang nakatitiyak kung bakit animnapu ang pinili nila. Pero ginamit ito ng mga astronomo, at umabot sa ating mga orasan!","Timeline ribbon: tablet, star chart, clock with minute and second hands, wristwatch.","WALANG NAKATITIYAK!","Mystery chord, ticks"),
("Ngayon, cesium atom na ang batayan ng segundo: mahigit siyam na bilyong tibok!","Weather-lab style atomic clock. Counter blurs to 9,192,631,770.","9,192,631,770","Rising hum, ding"),
("Ano ang kaya mong tapusin sa isang minuto? I-comment! Explore. Discover. Be amazed!","A 60-second timer runs down. End card.","60 segundo: GO!","Brand signature")],
facts=[("Babylonians inherited base 60 from the Sumerians",SCIAM,"VERIFIED"),("Why 60 was chosen is unknown; it is convenient for fractions",SCIAM,"VERIFIED / the reason itself is UNCERTAIN and the script says so"),("60 divides evenly by 2 to 6; 100 does not divide evenly by 3 or 6",CALC,"VERIFIED"),("The second = 9,192,631,770 periods of caesium-133 radiation",BIPM,"VERIFIED (exact, by definition)")],
myth="Babylonians did not have second hands. Minutes and seconds on clocks came many centuries later."),
}
