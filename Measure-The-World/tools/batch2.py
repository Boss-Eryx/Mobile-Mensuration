# Content for Batch 2. Same layout as batch1.py.
GUIN=("Guinness World Records, Tallest tree living","https://www.guinnessworldrecords.com/world-records/tallest-tree-living")
KOCH=("Koch et al. 2004, The limits to tree height, Nature 428","https://experts.nau.edu/en/publications/the-limits-to-tree-height/")
USU=("Utah State University Extension, Tree Height Measurement","https://extension.usu.edu/forestry/resources/kids-and-teachers/tree-height")
UBC=("UBC Big Trees, Height measurements","https://bigtrees.forestry.ubc.ca/measuring-trees/height-measurements/")
BW=("NOAA Fisheries, Blue Whale","https://www.fisheries.noaa.gov/species/blue-whale")
HEART=("NOAA Fisheries, The Big-Hearted Blue Whale","https://www.fisheries.noaa.gov/feature-story/big-hearted-blue-whale")
DRONE=("NOAA repository document 63136, drone measurements of whales","https://repository.library.noaa.gov/view/noaa/63136/noaa_63136_DS1.pdf")
FIBA=("FIBA Venue Guide (28 m court = 32 m total less 2 m at each end)","https://venueguide.fiba.basketball/vanue-design")
EV=("China Daily, Qomolangma remeasured at 8,848.86 m","https://govt.chinadaily.com.cn/s/202012/09/WS5fd09fc4498eaba5051bd741/qomolangma-remeasured-at-8-848-86-m.html")
HIGH=("NOAA Ocean Service, highest point on Earth","https://oceanservice.noaa.gov/facts/highestpoint.html")
APO=("BirdLife International, Mount Apo","https://datazone.birdlife.org/site/factsheet/mount-apo-iba-philippines")
CD=("WorldAtlas, deepest point in the ocean (quotes NOAA; secondary)","https://www.worldatlas.com/oceans/the-deepest-point-in-the-ocean.html")
SON=("UCGIS GIS&T Body of Knowledge, DC-03-033","https://gistbok-ltb.ucgis.org/current/print/concept/DC-03-033")
UP=("University of the Philippines Diliman, 1st Filipino to reach Emden Deep","https://upd.edu.ph/1st-filipino-to-reach-emden-deep-3rd-deepest-spot-on-earth/")
MMR=("GMA News, How much water is 200 mm rain (quotes PAGASA)","https://www.gmanetwork.com/news/scitech/weather/965580/explainer-how-much-water-is-200-mm-rain/story")
NWS=("US National Weather Service, 8 inch rain gage","https://www.weather.gov/iwx/coop_8inch")
OND=("GMA News, Ondoy and Carina-enhanced habagat rainfall (quotes PAGASA)","https://www.gmanetwork.com/news/scitech/weather/953562/pagasa-ondoy-carina-enhanced-habagat-brought-more-rain-in-24-hours/story")
WARN=("Cebu Daily News, What do color-coded rainfall warnings mean","https://cebudailynews.inquirer.net/546122/explainer-what-do-color-coded-rainfall-warnings-mean")
AVG=("NOAA Ocean Service, How deep is the ocean","https://oceanservice.noaa.gov/facts/oceandepth.html")
CALC=("Arithmetic, recomputed by tools/build.py","")
END=" Explore. Discover. Be amazed!"
EPS={
6:dict(topic="Mas mataas pa sa tatlumpung palapag",scenes=[
("May punong mas mataas pa sa gusaling tatlumpung palapag!","A 30-storey building stands alone. A redwood shoots up beside it and passes the roof.","MAS MATAAS SA 30 PALAPAG?","Whoosh up, ding"),
("Ito si Hyperion, isang redwood sa California. Mga one hundred sixteen meters ang taas! Pero paano nasukat iyon?","Redwood forest. A giant tape drops from the very top to the ground.","HYPERION ≈ 116 m","Tape zip, birds"),
("Ganito sa inyo: umatras hanggang forty-five degrees ang tingin mo sa tuktok. Ang layo mo sa puno, dagdagan ng taas ng mata mo. Iyan na ang taas ng puno!","Mango tree on flat ground. A right triangle with a 45° angle draws itself; the ground side swings up to match the trunk.","LAYO + TAAS NG MATA = TAAS NG PUNO","Footsteps, click, ding"),
("May hangganan ba ang taas? Tinatayang one hundred twenty-two hanggang one hundred thirty meters lang! Mas mataas pa roon, hirap nang umakyat ang tubig.","Cutaway trunk. Blue droplets climb and slow down near a dotted line at 122 to 130 m.","TINATAYANG LIMIT: 122–130 m","Droplets, low hum"),
("Kaya puwede mong sukatin ang puno sa bakuran, kahit hindi umaakyat!","Backyard tree with the triangle and a tape on the ground.","HINDI KAILANGANG UMAKYAT","Chime"),
("Anong pinakamataas na puno sa inyo? I-comment!"+END,"Three tree shapes with question marks. End card.","Ilang metro?","Brand signature")],
facts=[("Hyperion, a coast redwood in California, was measured at 116.07 m in 2019",GUIN,"VERIFIED"),("In 2006 the tree was climbed and measured with a dropped tape",GUIN,"VERIFIED"),("At 3 m per storey, 30 storeys = 90 m, less than 116 m",CALC,"VERIFIED (3 m per storey is an assumption)"),("At 45 degrees, height above the eye equals distance from the tree",USU,"VERIFIED (level ground)"),("Eye height must be added",UBC,"VERIFIED"),("Estimated maximum height for coast redwoods is 122 to 130 m, linked to lifting water",KOCH,"VERIFIED (estimate; assumes no mechanical damage)")],
myth="The 122 to 130 m limit is a scientific estimate for redwoods, not an exact law for every tree."),
7:dict(topic="Mas mahaba pa sa basketball court",scenes=[
("May hayop na mas mahaba pa sa buong basketball court!","A full court seen from above. A huge blue shape slides in and sticks out past both ends.","MAS MAHABA SA COURT?","Ball bounce, deep whale call"),
("Ito ang blue whale, ang pinakamalaking hayop sa mundo! Umaabot ito ng mga thirty-three meters.","Ocean. The whale swims in; a ruler runs from nose to tail.","HANGGANG ≈ 33 m","Water, tape zip"),
("Paano susukatin ang hayop na ayaw tumigil? Drone! Kukunan ito ng litrato mula sa itaas. Gamit ang taas ng lipad at laki sa larawan, makukuha ang haba!","A drone hovers. A photo frame snaps around the whale; an altitude line and pixel grid appear.","LITRATO + TAAS NG LIPAD = HABA","Drone hum, camera click"),
("Ang bigat? Hanggang isandaan at limampung tonelada! Parang dalawang libo at limandaang tao, kung tig-aanimnapung kilo!","Giant balance. The whale on one side; a grid of 2,500 dots fills the other until it levels.","≈ 150 TONELADA = 2,500 TAO","Rapid pops, heavy thud"),
("Puso pa lang nito, mga isandaan at walumpung kilo na!","A big heart beside three 60 kg weights on a scale.","PUSO ≈ 180 kg","Slow heartbeat"),
("Ilang ikaw ang kasinghaba ng blue whale? I-comment!"+END,"Plain figures line up end to end under the whale. End card.","33 m ÷ tangkad mo = ?","Brand signature")],
facts=[("Blue whales reach up to 110 ft (33.5 m) and 330,000 lb (149.7 tonnes)",BW,"VERIFIED (maximum, for Antarctic blue whales; most are smaller)"),("A FIBA basketball court is 28 m long",FIBA,"VERIFIED (search extract)"),("Drone photos plus altitude and focal length give body length",DRONE,"VERIFIED"),("150,000 kg / 60 kg = 2,500",CALC,"VERIFIED"),("A blue whale heart weighs about 400 lb (181 kg)",HEART,"VERIFIED (other sources give much higher figures)")],
myth="33 m and 150 tonnes are upper limits, so the script says 'umaabot' and 'hanggang'."),
8:dict(topic="Everest nga ba ang pinakamataas?",scenes=[
("Everest ang pinakamataas na bundok sa mundo. Sigurado ka?","Everest under a gold crown. The crown wobbles.","SIGURADO KA?","Fanfare, record scratch"),
("Depende iyan kung saan magsisimula ang sukat! Karaniwan, mula sa sea level: ang karaniwang taas ng dagat.","Cutaway of sea and land. A dotted sea level line runs under the mountain.","SEA LEVEL = 0 m","Waves, ding"),
("Mula sa sea level, panalo ang Everest: halos eight thousand eight hundred forty-nine meters! Mga satellite at anggulo ang ginamit sa pagsukat.","Everest with a height bar. A satellite sends beams to the summit; survey triangles appear.","EVEREST ≈ 8,849 m","Satellite beeps, ding"),
("Pero mula paanan hanggang tuktok, panalo ang Mauna Kea sa Hawaii! Mahigit ten thousand two hundred meters! Mahigit kalahati, nasa ilalim ng dagat!","The sea turns clear and shows Mauna Kea's hidden base. Both mountains stand side by side.","MAUNA KEA > 10,200 m","Bubbles, big reveal"),
("Sa Pilipinas, Mount Apo ang pinakamataas: two thousand nine hundred fifty-four meters mula sa sea level!","Green Mount Apo with a height bar.","MOUNT APO = 2,954 m","Birds, chime"),
("Anong bundok ang gusto mong akyatin? I-comment!"+END,"Three peaks with flags. End card.","Aling bundok?","Brand signature")],
facts=[("Everest is 8,848.86 m, announced by Nepal and China in 2020, from satellite and trigonometric surveys",EV,"VERIFIED"),("Mauna Kea rises more than 10,210 m from base to peak; 4,207 m is above sea level",HIGH,"VERIFIED"),("(10,210 - 4,207) / 10,210 = 59%, more than half under water",CALC,"VERIFIED"),("Mount Apo is 2,954 m, the highest in the Philippines",APO,"VERIFIED (one other page gives 3,143.6 m; NAMRIA figure not found)")],
myth="Highest above sea level and tallest from base to peak are different measurements."),
9:dict(topic="Lulubog ang Everest",scenes=[
("Kung ilulubog ang Mount Everest sa pinakamalalim na dagat, lubog pa rin ang tuktok!","Everest is lowered into a deep trench. Water closes over the summit.","LUBOG PA RIN!","Huge splash, bubbles"),
("Ito ang Challenger Deep sa Mariana Trench. Halos labing-isang kilometro ang lalim!","Descent past depth marks: 200 m, 4,000 m, 10,900 m. The light fades.","≈ 10.9 km","Sinking hum, pressure creaks"),
("Paano ito sinusukat? Sonar! Magpapadala ng tunog ang barko, saka hihintayin ang echo. Mga one thousand five hundred meters bawat segundo ang bilis nito sa tubig.","A ship sends rings of sound down; they bounce off the seabed. A stopwatch runs.","TUNOG SA TUBIG ≈ 1,500 m/s","Sonar ping, echo"),
("Sa Challenger Deep, halos labinlimang segundo bago bumalik ang echo! Hatiin sa dalawa, kasi papunta at pabalik ang tunog.","One ping goes down and up while the stopwatch reaches 14.6 s. The path splits into two arrows.","1,500 × 14.6 ÷ 2 ≈ 10,950 m","Ping, ticking, ding"),
("May ganito rin tayo! Emden Deep sa Philippine Trench. Mahigit sampung kilometro!","Plain map of the Philippines with the trench on the east side. A small submersible touches down.","EMDEN DEEP ≈ 10.5 km","Soft landing, proud chime"),
("Sisisid ka ba roon? Oo o hindi? I-comment!"+END,"Submersible lights blink beside OO and HINDI. End card.","OO o HINDI?","Brand signature")],
facts=[("Challenger Deep is about 10,935 m deep",CD,"VERIFIED (secondary source; surveys range from about 10,902 to 10,994 m)"),("10,935 - 8,849 = about 2,086 m of water above Everest's summit",CALC,"VERIFIED"),("Depth = travel time x about 1,500 m/s / 2",SON,"VERIFIED (sound speed varies with the water)"),("2 x 10,935 / 1,500 = 14.6 s",CALC,"VERIFIED (approximate)"),("Average ocean depth is about 3,682 m",AVG,"VERIFIED (estimate)"),("Filipino scientist Deo Onda reached Emden Deep in March 2021 (pinned comment)",UP,"VERIFIED"),("Emden Deep in the Philippine Trench is about 10,540 m deep",UP,"VERIFIED (other sources give 10,360 to 10,400 m)")],
myth="Deep ocean depths carry an uncertainty of tens of meters, so the script says 'halos' and 'mahigit'."),
10:dict(topic="Isang milimetro, isang litro",scenes=[
("Isang milimetrong ulan. Kaunti lang ba iyon? Tingnan natin!","A single drop beside a ruler showing 1 mm.","1 mm LANG?","Single drip"),
("Ang isang milimetrong ulan sa isang metro kuwadrado ay isang litrong tubig!","A 1 m × 1 m tile gets a thin film of water. The film gathers into a 1 L bottle.","1 mm × 1 m² = 1 L","Light rain, pour"),
("Rain gauge ang panukat. Sinasalo ng malapad na bibig ang ulan, papunta sa makitid na tubo. Sampung beses na tumataas ang tubig, kaya mas madaling basahin!","Cutaway rain gauge. Rain enters the funnel; the tube fills ten times higher beside a scale.","1 mm ULAN → 10 mm SA TUBO","Rain, rising tone"),
("Noong Ondoy, umabot sa four hundred fifty-five millimeters ang ulan sa Quezon City sa loob ng isang araw. Apat na raan limampu't limang litro bawat metro kuwadrado!","Grey sky, no people. The 1 m² tile fills to 455 mm beside a ruler.","ONDOY, 2009: 455 mm","Heavy rain, low drum"),
("Kapag mahigit tatlumpung milimetro sa isang oras, red warning na! Maghanda at makinig sa PAGASA.","Three lamps light up: yellow, orange, red, each with its mm range.","RED: MAHIGIT 30 mm / ORAS","Alert tone"),
("Umuulan ba sa inyo ngayon? I-comment ang lugar ninyo!"+END,"Umbrella opens under light rain. End card.","Umuulan ba?","Brand signature")],
facts=[("1 mm of rain on 1 m² = 1 L",MMR,"VERIFIED (exact)"),("In a standard gauge the tube has one-tenth the area of the funnel, so water stands 10 times higher",NWS,"VERIFIED (US standard type; other gauges differ)"),("Science Garden, Quezon City recorded 455 mm in 24 hours, 8 a.m. Sept 26 to 8 a.m. Sept 27, 2009",OND,"VERIFIED"),("Yellow is 7.5 to 15 mm and orange 15 to 30 mm in an hour",WARN,"VERIFIED (news report; confirm on PAGASA's site)"),("PAGASA red rainfall warning: more than 30 mm in an hour, expected to continue",WARN,"VERIFIED (news report of the PAGASA rule; confirm on PAGASA's site)")],
myth="Ondoy's 455 mm is not the all-time record. Later storms brought more, so the script does not call it a record."),
}
