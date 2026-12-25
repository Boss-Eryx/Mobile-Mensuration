# Content for Batches 3 and 4 (EP11 to EP20). Same layout as batch1.py.
NISTT=("NIST, SI Units - Temperature","https://www.nist.gov/pml/weights-and-measures/si-units-temperature")
WIKF=("Wikipedia, Fahrenheit (secondary)","https://wikipedia.com/wiki/DegF")
LUM=("Lumen Learning, Temperature Scales","https://courses.lumenlearning.com/esc-mathforliberalartscorequisite/chapter/temperature-scales/")
MED=("MedlinePlus, Body temperature norms","https://medlineplus.gov/ency/article/001982.htm")
FEV=("Cleveland Clinic, Fever","https://my.clevelandclinic.org/health/articles/10880-fever")
TRB=("Toll Regulatory Board, Speed limit FAQ","https://trb.gov.ph/index.php/faqs/speed-limit")
STOP=("Driving Tests NZ, quoting Queensland Government (secondary)","https://www.drivingtests.co.nz/resources/?p=952")
BOLT=("Wikipedia, Footspeed (secondary)","https://www.wikipedia.org/wiki/Footspeed")
FIBA=("FIBA Venue Guide (28 m court = 32 m total less 2 m at each end)","https://venueguide.fiba.basketball/vanue-design")
NOISY=("NIDCD, How Loud Is Too Loud?","https://www.nidcd.nih.gov/health/how-loud-too-loud")
BELL=("NIDCD Noisy Planet, Alexander Graham Bell's Contributions","https://www.noisyplanet.nidcd.nih.gov/have-you-heard/alexander-graham-bell-contributions-science-of-hearing")
NIHL=("NIDCD Noisy Planet, What Is Noise-Induced Hearing Loss?","https://www.noisyplanet.nidcd.nih.gov/parents/what-is-noise-induced-hearing-loss")
NIOSH=("NIOSH, Understand Noise Exposure","https://www.cdc.gov/niosh/noise/prevent/understand.html")
ASHA=("ASHA, Noise and apps","https://www.asha.org/siteassets/ais/ais-noise-and-apps.pdf")
BIPM=("BIPM, SI base unit: metre","https://bipm.org/en/si-base-units/metre")
NLY=("NASA Science, What is a light-year?","https://science.nasa.gov/exoplanets/what-is-a-light-year/")
EFS=("NASA NSSDC, Earth Fact Sheet","https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html")
GPS=("GPS.gov, Trilateration","https://www.gps.gov/trilateration")
NGPS=("NIST, How Do You Measure Your Location Using GPS?","https://www.nist.gov/how-do-you-measure-it/how-do-you-measure-your-location-using-gps")
NANO=("National Nanotechnology Initiative, Just How Small Is Nano?","https://www.nano.gov/about-nanotechnology/just-how-small-is-nano/")
CRS=("Congressional Research Service, Nanotechnology: A Policy Primer","https://sgp.fas.org/crs/misc/RL34511.pdf")
ECOLI=("NCBI Bookshelf, Size Limits of Very Small Microorganisms","https://www.ncbi.nlm.nih.gov/books/NBK224751/")
LIGO=("LIGO Caltech, Facts","https://ligo.caltech.edu/page/facts")
MOON=("NASA Space Place, How Far Away Is the Moon?","https://spaceplace.nasa.gov/moon-distance/en/")
LLR=("NASA JPL, Apollo 11 Experiment Continues to Return Valuable Data","https://www.jpl.nasa.gov/news/apollo-11-experiment-continues-to-return-valuable-data/")
LASER=("NASA, Laser Beams Reflected Between Earth and Moon Boost Science","https://www.nasa.gov/missions/lro/laser-beams-reflected-between-earth-and-moon-boost-science/")
AU=("NASA JPL, Glossary: astronomical unit","https://ssd.jpl.nasa.gov/glossary/au.html")
PERI=("NASA StarChild, When is Earth closest to the Sun?","https://starchild.gsfc.nasa.gov/docs/StarChild/questions/question53.html")
TILT=("NOAA NESDIS, Why does Earth have Seasons?","https://www.nesdis.noaa.gov/about/k-12-education/understanding-our-planet/why-does-earth-have-seasons")
JUP=("NASA Science, Jupiter Facts","https://science.nasa.gov/jupiter/jupiter-facts/")
EJUP=("ESA, Facts about Jupiter","https://www.esa.int/Science_Exploration/Space_Science/Juice/Facts_about_Jupiter")
MW=("NASA Imagine the Universe, The Milky Way","https://imagine.gsfc.nasa.gov/features/cosmic/milkyway_info.html")
MW2=("NASA Imagine the Universe, Milky Way Galaxy","https://imagine.gsfc.nasa.gov/science/objects/milkyway1.html")
CHIP=("US Department of Energy, Smallest Transistor Ever","https://www.energy.gov/science/bes/articles/smallest-transistor-ever")
PSL=("NASA Science, Planet Sizes and Locations","https://science.nasa.gov/solar-system/planets/planet-sizes-and-locations-in-our-solar-system/")
ESUN=("ESA, Space Weather (Sun diameter = 109 Earths)","https://sci.esa.int/web/cluster/-/33273-space-weather?fbodylongid=1176")
PAR=("ESA, Measuring stellar distances by parallax","https://sci.esa.int/web/gaia/-/53278-measuring-stellar-distances-by-parallax")
GAIA=("ESA, How does Gaia study the Milky Way?","https://www.esa.int/Science_Exploration/Space_Science/Gaia/How_does_Gaia_study_the_Milky_Way")
CEPH=("NASA JPL, Cosmology Standard Candle Not So Standard After All","https://www.jpl.nasa.gov/news/cosmology-standard-candle-not-so-standard-after-all/")
LAD=("University of Maryland, ASTR121 class 17: distance ladder","https://www.astro.umd.edu/~miller/teaching/astr121s18/class17.pdf")
CALC=("Arithmetic, recomputed by tools/build.py","")
END=" Explore. Discover. Be amazed!"
EPS={
11:dict(topic="32 degrees: mainit o nagyeyelo?",scenes=[
("Thirty-two degrees. Mainit ba o nagyeyelo? Depende!","A big 32° stands between a blazing sun and an ice block.","32°: MAINIT O MALAMIG?","Sizzle, ice crack"),
("Sa Celsius, mainit na araw iyan sa Pilipinas. Sa Fahrenheit, diyan nagyeyelo ang tubig!","Two thermometers side by side. The Celsius one glows over a beach; the Fahrenheit one frosts over an ice cube.","32°C ≠ 32°F","Sea breeze, frost crackle"),
("Zero Celsius, yelo. Isandaan, kumukulo. Sa Fahrenheit: thirty-two at two hundred twelve. Para mag-convert: Celsius times one point eight, plus thirty-two!","The same glass freezes, then boils, between both scales. The formula builds piece by piece.","°F = (°C × 1.8) + 32","Freeze, bubbles, click per step"),
("May isang temperaturang pareho sila: negative forty! Negative forty Celsius ay negative forty Fahrenheit din. Doon lang sila nagtatagpo!","Both columns drop past zero and meet at one line.","−40°C = −40°F","Falling tone, icy ding"),
("Kaya laging tingnan ang unit! Ang one hundred Fahrenheit, halos lagnat. Ang one hundred Celsius, kumukulong tubig!","A clinical thermometer beside a boiling kettle, both reading 100.","100°F ≈ 37.8°C","Beep, kettle whistle"),
("Ilang degrees sa inyo ngayon? I-comment!"+END,"A thermometer with a question mark. End card.","Ilang °C?","Brand signature")],
facts=[("F = C x 1.8 + 32, exact",NISTT,"VERIFIED"),("Water freezes at 0 C / 32 F and boils at 100 C / 212 F",LUM,"VERIFIED (at sea level pressure)"),("The scales meet only at -40",WIKF,"VERIFIED (also recomputed)"),("100 F = 37.8 C",CALC,"VERIFIED"),("Fever is usually 100.4 F (38 C) or higher, so 100 F is just under it",FEV,"VERIFIED"),("Average normal body temperature is about 37 C, with a range",MED,"VERIFIED")],
myth="100 F is slightly below the usual fever line, so the script says 'halos lagnat'. This is not medical advice."),
12:dict(topic="Isang basketball court kada segundo",scenes=[
("Isang segundo lang! Gaano kalayo ang takbo ng kotseng one hundred kilometers per hour?","A toy-like car waits at a line. A one-second timer flashes.","1 SEGUNDO = ? METRO","Engine rev, tick"),
("Mga dalawampu't walong metro! Halos isang buong basketball court, bawat segundo!","The car crosses a full court as the timer counts one second.","100 km/h ≈ 28 m/s","Zoom, ball bounce"),
("Ang speed ay layo na hinati sa oras. Si Usain Bolt? Halos forty-five kilometers per hour sa pinakamabilis niya. Wala pang kalahati!","The formula appears. Two lanes: a plain runner marker and the car. The car pulls far ahead.","SPEED = LAYO ÷ ORAS","Footsteps, whoosh"),
("Biglang preno! Bago ka pa makatapak, mga apatnapu't dalawang metro na ang natakbo. Bago huminto: halos isandaang metro!","Road seen from the side. A yellow bar grows to 42 m, then a red bar to 98 m.","42 m + 56 m = 98 m","Heartbeat, brake squeal"),
("Kaya one hundred ang limit ng kotse sa expressway. Dumistansya, lalo na kung basa ang daan!","Expressway with a 100 sign. The gap between two cars widens; rain starts.","LIMIT: 100 km/h","Rain, soft chime"),
("Anong pinakamabilis na nasakyan mo? I-comment!"+END,"Jeepney, bus and plane shapes with question marks. End card.","Ilang km/h?","Brand signature")],
facts=[("100 km/h = 27.8 m/s; a FIBA court is 28 m",FIBA,"VERIFIED (recomputed)"),("Usain Bolt averaged 44.72 km/h between 60 and 80 m in Berlin, 2009",BOLT,"VERIFIED (secondary; peak estimates differ slightly)"),("At 100 km/h on a dry road: about 42 m reaction + 56 m braking = 98 m",STOP,"VERIFIED (secondary; figures differ between agencies)"),("A wet road needs more distance (about 122 m)",STOP,"VERIFIED (secondary)"),("The limit for cars on NLEX and SLEX is 100 km/h",TRB,"VERIFIED (some expressways are lower, such as NAIAX at 60)")],
myth="Stopping distance changes with the driver, car and road, so the script says 'mga' and 'halos'."),
13:dict(topic="Ang 60 dB ay hindi doble ng 30 dB",scenes=[
("Doble ba ng thirty decibels ang sixty? Hindi! Isang libong beses!","Two speakers, 30 and 60. The second one's bar bursts out of the frame.","60 dB = 2 × 30 dB?","Whisper, then boom"),
("Ang tunog ay panginginig ng hangin. Decibel ang sukat ng lakas nito. Bulong: mga thirty. Usapan: mga sixty.","A speaker cone pushes rings of air dots. A meter needle moves from 30 to 60.","BULONG 30 · USAPAN 60","Hum, whisper, soft chatter"),
("Bawat dagdag na ten decibels, sampung beses ang intensity! Sampu, isandaan, isang libo! Pero sa tainga mo, parang dumodoble lang.","Blocks multiply by ten three times. A small ear icon shows only a step up.","+10 dB = ×10","Pop, pop, big pop"),
("Kailan delikado? Sa eighty-five decibels, hanggang walong oras lang. Sa one hundred, mga labinlimang minuto na lang!","A clock ring shrinks from 8 hours to 15 minutes as the meter climbs into red.","85 dB: 8 ORAS · 100 dB: 15 MIN","Ticking gets faster"),
("Kaya hinaan ang earphones at videoke! Ang nasirang pandinig, hindi na bumabalik.","Volume knob turns down; the red meter returns to green.","HINAAN ANG VOLUME","Music fades"),
("Anong pinakamaingay sa lugar ninyo? I-comment!"+END,"Tricycle, videoke and rooster shapes with a meter. End card.","Ilang dB?","Brand signature")],
facts=[("A whisper is about 30 dBA and conversation about 60 to 70 dBA",NOISY,"VERIFIED"),("Each 10 dB is 10 times the intensity but sounds about twice as loud",BELL,"VERIFIED"),("30 dB more is 1,000 times the intensity",ASHA,"VERIFIED"),("NIOSH limit is 85 dBA over 8 hours, halved for each 3 dBA",NIOSH,"VERIFIED (workplace limit)"),("85 + 15 dB: 8 hours halved 5 times = 15 minutes at 100 dBA",CALC,"VERIFIED (NIDCD says about 14 minutes)"),("Noise-induced hearing loss can be permanent",NIHL,"VERIFIED")],
myth="1,000 times is intensity, not loudness to the ear. Scene 3 says so."),
14:dict(topic="Mahigit pitong ikot sa mundo sa isang segundo",scenes=[
("Sa isang segundo, kaya nitong umikot sa mundo nang mahigit pitong beses! Ano ito?","A glowing dot races round the globe; a counter reaches 7.","7 IKOT SA 1 SEGUNDO?","Fast whooshes"),
("Liwanag! Halos three hundred thousand kilometers bawat segundo!","The dot becomes a beam. The number rolls up beside it.","≈ 300,000 km/s","Bright shimmer"),
("At eksakto ang bilang na iyan! Bakit? Dahil ang metro mismo, nakabatay na sa liwanag: ang layong natatakbo nito sa napakaliit na bahagi ng isang segundo.","A metre bar appears. Light crosses it once while a second splits into tiny slices.","299,792,458 m/s","Laser hum, precise click"),
("Kahit ganoon kabilis, mahigit walong minuto bago umabot sa atin ang sikat ng Araw! Ang nakikita mong liwanag, umalis pa kanina.","Light leaves the Sun; a clock counts to 8:20 as it reaches Earth. Labelled not to scale.","8 MIN 20 SEG","Slow rising tone"),
("Gamit mo rin ito! Sa GPS, oras ng signal ang sinusukat, para malaman kung nasaan ka.","Four satellites send rings to a phone; a map pin drops.","ORAS × BILIS = LAYO","Satellite beeps, pin drop"),
("Kung kasimbilis ka ng liwanag, saan ka pupunta? I-comment!"+END,"A beam splits toward the Moon, a beach and a star. End card.","Saan ka pupunta?","Brand signature")],
facts=[("Light travels at exactly 299,792,458 m/s in vacuum, and the metre is defined from it",BIPM,"VERIFIED"),("299,792 km/s / 40,075 km = 7.5 trips round the equator",CALC,"VERIFIED (illustration; light does not curve around Earth)"),("Earth's equatorial radius is 6,378.137 km",EFS,"VERIFIED"),("Sunlight takes about 8 minutes 20 seconds to reach Earth",NLY,"VERIFIED (average)"),("GPS receivers turn signal travel time into distance using the speed of light",GPS,"VERIFIED"),("Four satellites are needed for a position",NGPS,"VERIFIED")],
myth="The round-the-world image only shows scale. Do not show anyone looking straight at the Sun."),
15:dict(topic="Mas maliit pa sa atom",scenes=[
("Mas maliit pa sa atom, kaya nating sukatin! Paano?","A ruler zooms in and in until its lines vanish.","GAANO KALIIT?","Zoom whoosh"),
("Hatiin ang isang milimetro sa isang libo: isang micrometer! Ganyan ang sukat ng bacteria.","One millimetre splits into slices. A rod-shaped bacterium fits beside one slice.","1 mm = 1,000 µm","Slice, pop"),
("Hatiin ulit sa isang libo: isang nanometer! Ang hibla ng buhok, mga eighty thousand hanggang one hundred thousand nanometers ang kapal!","Zoom again. A hair stands like a giant trunk beside a tiny nanometre mark.","1 µm = 1,000 nm","Zoom, deep thud"),
("Mas maliit pa! Ang LIGO, dinisenyong makadama ng galaw na one ten-thousandth ng lapad ng proton! Laser ang gamit.","Two long laser arms meet. A proton sphere is cut to a sliver.","1/10,000 NG PROTON","Laser hum, chirp"),
("Bakit mahalaga? Ang mga chip ng cellphone mo, may mga bahaging nanometers lang ang laki!","A phone opens; the chip zooms into tiny blocks.","NANOMETERS SA CHIP","Electronic ticks"),
("Ano ang pinakamaliit na nakita mo? I-comment!"+END,"Ant, sand and dust shapes under a lens. End card.","Gaano kaliit?","Brand signature")],
facts=[("E. coli is about 1 to 2 micrometres long",ECOLI,"VERIFIED (bacteria vary widely)"),("A human hair is about 80,000 to 100,000 nanometres wide",CRS,"VERIFIED"),("A gold atom is about a third of a nanometre across",NANO,"VERIFIED"),("At its most sensitive, LIGO is designed to detect a change of 1/10,000 the width of a proton",LIGO,"VERIFIED (design figure; the first detection was about 1/1,000)"),("Transistor gates in commercial chips are about 20 nanometres long",CHIP,"VERIFIED (older page; sizes keep shrinking)")],
myth="LIGO measures a change in distance, not the size of an object, and no single 'smallest thing' record is claimed."),
16:dict(topic="Tatlumpung Earth ang pagitan",scenes=[
("Ilang Earth ang kasya sa pagitan natin at ng Buwan? Tatlo? Sampu?","Earth and Moon with an empty gap. Question marks hop across.","ILANG EARTH?","Pop, pop"),
("Mga tatlumpu! Karaniwang three hundred eighty-four thousand kilometers ang layo ng Buwan.","Thirty small Earths line up to the Moon, at true scale.","≈ 384,400 km = 30 EARTH","Fast pops, ding"),
("Paano nasukat? Nag-iwan ng mga reflector doon ang Apollo astronauts! Tinatamaan ng laser, at bumabalik ang liwanag. Mga dalawa't kalahating segundo, balikan!","A laser leaves Earth, hits a reflector panel and returns. A timer stops at 2.5 s.","BALIKAN ≈ 2.5 SEGUNDO","Laser, tick, ding"),
("At may natuklasan tayo: lumalayo ang Buwan! Mga three point eight centimeters bawat taon. Napakabagal, pero nasusukat!","The Moon edges outward beside a ruler marked 3.8 cm. Labelled not to scale.","LUMALAYO: ≈ 3.8 cm/TAON","Slow creak, chime"),
("Kung may daan papunta roon, sa one hundred kilometers per hour, mga isandaan at animnapung araw ang biyahe!","A tiny car drives a ribbon road to the Moon; calendar pages fly.","≈ 160 ARAW","Engine, page flips"),
("Sino ang isasama mo sa Buwan? I-comment!"+END,"Two empty seats in a small rocket. End card.","Sino?","Brand signature")],
facts=[("The Moon averages 384,400 km away, about 30 Earths",MOON,"VERIFIED (28 to 32 Earths over its orbit)"),("Apollo astronauts left retroreflectors used for laser ranging",LLR,"VERIFIED"),("Round trip is about 2.5 seconds",LASER,"VERIFIED (recomputed: 2.56 s)"),("The Moon recedes about 3.8 cm a year",LLR,"VERIFIED (one JPL page says 3.7)"),("384,400 km / 100 km/h = 160 days non-stop",CALC,"VERIFIED (imaginary road)")],
myth="Distance is centre to centre and changes through the month, so the script says 'karaniwang' and 'mga'."),
17:dict(topic="Pinakamalapit tayo sa Araw tuwing Enero",scenes=[
("Pinakamalapit tayo sa Araw tuwing Enero! E bakit mas malamig?","Calendar on January. Earth slides near the Sun while a scarf shape shivers.","ENERO: PINAKAMALAPIT?","Wind, record scratch"),
("Karaniwan, mga one hundred fifty million kilometers ang layo natin sa Araw. Ang tawag diyan: one astronomical unit!","A line joins Sun and Earth. A label AU snaps on.","1 AU ≈ 150 MILYON km","Rising tone, snap"),
("Pero hindi perpektong bilog ang ikot ng Earth. Sa Enero, mga one hundred forty-seven million kilometers. Sa Hulyo, mga one hundred fifty-two million!","The orbit draws itself from above. Two distance bars compare January and July.","147 vs. 152 MILYON km","Orbit hum, two dings"),
("Hindi layo ang dahilan ng seasons, kundi ang tagilid na axis ng Earth! Sa Enero, nakahilig palayo sa Araw ang hilaga, kaya mas malamig.","Earth tilts 23.4°. The north leans away and turns bluish.","TILT ≈ 23.4°","Creak, cold chime"),
("Gamit ang AU, madali ang layo ng iba: Mars, one point five. Jupiter, five point two. Neptune, mga tatlumpu!","Planets stand on a ruler marked in AU.","MARS 1.5 · JUPITER 5.2 · NEPTUNE 30","Pop per planet"),
("Malapit ba sa Araw ang birthday mo? I-comment ang buwan!"+END,"Orbit with twelve month dots. End card.","Anong buwan?","Brand signature")],
facts=[("1 au = 149,597,870.7 km exactly, about the average Earth-Sun distance",AU,"VERIFIED"),("Perihelion 147.1 million km, aphelion 152.1 million km",EFS,"VERIFIED"),("Earth is closest to the Sun in early January",PERI,"VERIFIED"),("Seasons come from the tilt, not distance",TILT,"VERIFIED"),("Axial tilt is 23.44 degrees",EFS,"VERIFIED"),("Mars is about 1.5 AU, Jupiter 5.2 AU and Neptune 30 AU from the Sun",PSL,"VERIFIED (averages)")],
myth="January is cooler in the northern half only; the southern half has summer. The scene shows both halves."),
18:dict(topic="Kung holen ang Earth, basketball ang Jupiter",scenes=[
("Kung holen ang Earth, gaano kalaki ang pinakamalaking planeta?","A blue marble rolls to a stop beside a covered object.","KUNG HOLEN ANG EARTH...","Marble roll, drum"),
("Parang basketball! Iyan ang Jupiter. Labing-isang Earth ang kasya sa lapad nito!","The cover lifts: Jupiter at ball size. Eleven marbles line up across it.","JUPITER = 11 EARTH ANG LAPAD","Ball bounce, eleven pops"),
("Ihanay natin, mula pinakamaliit: Mercury, Mars, Venus, Earth, Neptune, Uranus, Saturn, at Jupiter!","The planets roll in one by one, at true relative size.","MULA MALIIT HANGGANG MALAKI","Rising note per planet"),
("Kung hungkag ang Jupiter, mga isang libong Earth ang kasya! At mahigit doble ang mass nito sa lahat ng ibang planeta, pinagsama!","Marbles pour into a clear Jupiter. Then a balance tips against the other seven.","≈ 1,000 EARTH SA LOOB","Marble pour, heavy thud"),
("Pero hindi planeta ang pinakamalaki sa solar system. Ang Araw! Mga one hundred nine na Earth ang lapad!","The camera pulls back; the Sun's edge fills the screen behind Jupiter.","ARAW = 109 EARTH ANG LAPAD","Deep swell"),
("Anong paborito mong planeta? I-comment!"+END,"Eight planets with a question mark. End card.","Alin sa walo?","Brand signature")],
facts=[("Jupiter's equatorial diameter is 142,984 km, 11 times Earth's",EJUP,"VERIFIED"),("About 1,000 Earths would fit in a hollow Jupiter",JUP,"VERIFIED (older NASA pages say more than 1,300)"),("Jupiter has more than twice the mass of the other planets combined",JUP,"VERIFIED"),("Size order: Mercury, Mars, Venus, Earth, Neptune, Uranus, Saturn, Jupiter",PSL,"VERIFIED (by diameter)"),("The Sun is about 109 Earths across",ESUN,"VERIFIED"),("A 24 cm ball / 11.2 = a 2.1 cm marble",CALC,"VERIFIED (a large marble; illustration)")],
myth="Eleven is the width; a thousand is the volume. The labels must say which one."),
19:dict(topic="Isandaang libong taon kahit kasimbilis ng liwanag",scenes=[
("Kahit kasimbilis ka ng liwanag, isandaang libong taon bago mo ito matawid!","A beam enters a dark disc and crawls. A year counter spins.","100,000 TAON?","Deep whoosh"),
("Ito ang Milky Way, ang galaxy natin! Mga one hundred thousand light-years ang lapad!","The disc lights up into a spiral; a ruler spans it.","≈ 100,000 LIGHT-YEARS","Shimmer, tape zip"),
("Layo ang light-year, hindi oras! Ito ang layong natatakbo ng liwanag sa isang taon: mga nine point five trillion kilometers!","A beam runs along a road of twelve month markers, then turns into one ruler.","1 LIGHT-YEAR ≈ 9.5 TRILYON km","Beam hum, ding"),
("Ilan ang bituin? Tinatayang isandaang bilyon, o higit pa! Kung isa bawat segundo ang bilang mo, mahigit tatlong libong taon!","Star dots pour in while a counter ticks one by one.","≥ 100 BILYONG BITUIN","Ticks, then rush"),
("Nasaan tayo? Wala sa gitna! Mga twenty-six thousand light-years mula sa sentro.","A pin drops on a spiral arm; a line runs to the glowing centre.","NANDITO TAYO","Pin drop"),
("Nakita mo na ba ang Milky Way sa langit? Saan? I-comment!"+END,"Night sky with a pale band over hills. End card.","Saan mo nakita?","Brand signature")],
facts=[("The Milky Way is about 100,000 light-years across",MW,"VERIFIED (estimates vary)"),("It holds about 100 billion stars; other estimates go higher",MW2,"VERIFIED (estimate)"),("A light-year is about 9.46 trillion km and measures distance",NLY,"VERIFIED"),("The Sun is about 8 kpc, or 26,000 light-years, from the centre",MW,"VERIFIED (estimates run from 25,000 to 28,000)"),("100 billion seconds = about 3,170 years",CALC,"VERIFIED")],
myth="No photo shows our galaxy from outside, so the spiral is labelled as an illustration."),
20:dict(topic="Ang hinlalaki mo, panukat ng bituin",scenes=[
("Walang ruler na aabot sa bituin. Paano natin nasusukat ang layo?","A ruler stretches toward a star, runs out and droops.","PAANO SUSUKATIN?","Stretch, boing"),
("Itaas ang hinlalaki. Ipikit ang isang mata, tapos ang kabila. Parang gumalaw! Parallax ang tawag diyan.","A simple thumb shape in front of a wall of dots. It jumps left and right as the view switches.","PARALLAX","Click left, click right"),
("Ganyan din sa bituin! Tingnan ngayon, tapos ulit makalipas ang anim na buwan, sa kabilang dulo ng ikot ng Earth. Mas maliit ang galaw, mas malayo!","Earth on two sides of its orbit. Two sight lines cross at a near star and a triangle appears.","MALIIT NA GALAW = MALAYO","Orbit hum, triangle ding"),
("Paano kung sobrang layo? May mga bituing Cepheid! Sa bilis ng pagkurap, alam ang tunay na liwanag. Kapag mas malabo ang dating, mas malayo!","Two stars pulse at the same speed. The far one looks dimmer; a distance bar grows.","CEPHEID: BITUING PUMIPINTIG","Slow pulses"),
("Sa malapit, radar at laser. Baitang-baitang ang paraan: ang cosmic distance ladder!","A ladder rises: radar and laser, parallax, Cepheids.","COSMIC DISTANCE LADDER","Three rising steps"),
("Sinubukan mo ba ang hinlalaki? Gumalaw ba? I-comment!"+END,"The thumb jumps between two dots. End card.","Gumalaw ba?","Brand signature")],
facts=[("Parallax can be shown with a thumb and two eyes",GAIA,"VERIFIED"),("Star parallax uses Earth's orbit and simple trigonometry; nearest stars shift under one arcsecond",PAR,"VERIFIED"),("A Cepheid's pulsation rate shows its true brightness, so its apparent brightness shows distance",CEPH,"VERIFIED"),("Radar is the first rung of the distance ladder",LAD,"VERIFIED (course slides)"),("Lasers measure the Moon's distance",LLR,"VERIFIED")],
myth="Real star shifts are far too small to see by eye, so the animation is labelled exaggerated."),
}
