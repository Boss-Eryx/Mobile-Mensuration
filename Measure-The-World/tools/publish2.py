"""Batch 2 captions and publishing packages. Run from Measure-The-World."""
import sys;sys.path.insert(0,'tools')
import batch2
B='#AnongSukat {} #MathTagalog #AlamMoBa #LearnOnReels'
D={
6:('Tree-Height','Mas mataas pa sa 30 palapag ang punong ito!','''Mas mataas pa sa gusaling 30 palapag ang punong ito! 🌳😱

Siya si Hyperion, isang redwood sa California na mga 116 metro ang taas.

Sa video na ito:
✅ Gaano kataas ang pinakamataas na kilalang puno
✅ Paano sukatin ang puno nang hindi umaakyat
✅ Bakit may hangganan ang taas ng puno

Anong pinakamataas na puno sa inyo? I-comment mo! 👇

I-follow ang Anong Sukat para sa susunod na episode: ang hayop na mas mahaba pa sa basketball court! 🐋''','#Puno #Hyperion #Trigonometry #Nature','Subukan: umatras hanggang 45° ang tingin mo sa tuktok. Layo + taas ng mata mo = taas ng puno! 📐','This tree is taller than a 30-storey building! 🌳 Hyperion, a coast redwood in California, stands about 116 meters. You can measure a tree without climbing it: step back until you look up at 45°, then add your eye height to the distance. What is the tallest tree near you?','Anong pinakamataas na puno sa inyo?','Taas ng pinakamataas na kilalang puno, at paano sumukat ng puno gamit ang 45 degrees.'),
7:('Blue-Whale','Mas mahaba pa sa basketball court!','''May hayop na mas mahaba pa sa buong basketball court! 🐋🏀

Ang blue whale ang pinakamalaking hayop sa mundo. Umaabot ito ng mga 33 metro!

Sa video na ito:
✅ Gaano kahaba at kabigat ang blue whale
✅ Paano ito sinusukat gamit ang drone
✅ Gaano kabigat ang puso nito

Ilang ikaw ang kasinghaba ng blue whale? I-comment ang sagot mo! 👇

I-follow ang Anong Sukat para sa susunod na episode: Everest nga ba ang pinakamataas na bundok? 🏔️''','#BlueWhale #Balyena #Drone #OceanLife','Paano kuwentahin: 33 ÷ tangkad mo sa metro. Kung 1.65 m ka, 20 ikaw ang kasinghaba nito! 🐋','There is an animal longer than a full basketball court! 🐋 Blue whales can reach about 33 meters and 150 tonnes, about as heavy as 2,500 people of 60 kg each. Scientists measure them with drone photos. How many of you would match one whale?','Ilang ikaw ang kasinghaba ng blue whale?','Haba, bigat at puso ng blue whale, at paano ito sinusukat gamit ang drone.'),
8:('Mountain-Height','Everest nga ba ang pinakamataas?','''Everest ang pinakamataas na bundok sa mundo. Sigurado ka? 🏔️🤔

Depende iyan kung saan magsisimula ang sukat!

Sa video na ito:
✅ Bakit mula sa sea level ang karaniwang sukat
✅ Bakit panalo ang Mauna Kea mula paanan hanggang tuktok
✅ Gaano kataas ang Mount Apo

Anong bundok ang gusto mong akyatin? I-comment mo! 👇

I-follow ang Anong Sukat para sa susunod na episode: gaano kalalim ang dagat? 🌊''','#MountEverest #MountApo #MaunaKea #Bundok','Everest: 8,849 m mula sa sea level. Mauna Kea: mahigit 10,200 m mula paanan hanggang tuktok. Alin ang panalo para sa iyo? 🏔️','Is Everest really the tallest mountain? 🏔️ From sea level, yes: about 8,849 m. From base to peak, Mauna Kea in Hawaii wins with more than 10,200 m, and over half of it is under the sea! In the Philippines, Mount Apo is the highest at 2,954 m. Which mountain would you climb?','Anong bundok ang gusto mong akyatin?','Paano sinusukat ang bundok: Everest, Mauna Kea at Mount Apo.'),
9:('Ocean-Depth','Kasya ang Everest sa ilalim ng dagat!','''Kung ilulubog ang Mount Everest sa pinakamalalim na dagat, lubog pa rin ang tuktok! 🌊😱

Halos 11 kilometro ang lalim ng Challenger Deep!

Sa video na ito:
✅ Gaano kalalim ang pinakamalalim na bahagi ng dagat
✅ Paano sinusukat ang lalim gamit ang tunog
✅ Ang napakalalim na dagat sa Pilipinas

Sisisid ka ba roon? OO o HINDI? I-comment mo! 👇

I-follow ang Anong Sukat para sa susunod na episode: gaano karami ang 1 milimetrong ulan? 🌧️''','#ChallengerDeep #PhilippineTrench #EmdenDeep #Sonar','Alam mo ba? Noong 2021, narating ng Pilipinong siyentipikong si Dr. Deo Onda ang Emden Deep! 🇵🇭','Put Mount Everest in the deepest part of the ocean and its peak would still be under water! 🌊 Challenger Deep is almost 11 km deep, and we measure it with sound. The Philippines has a very deep spot too: Emden Deep, more than 10 km down. Would you dive there?','Sisisid ka ba roon? Oo o hindi?','Lalim ng dagat, sonar, at ang Emden Deep sa Philippine Trench.'),
10:('Rainfall','1 milimetrong ulan: kaunti lang ba?','''Isang milimetrong ulan. Kaunti lang ba iyon? 🌧️🤔

Sa bawat metro kuwadrado, isang litrong tubig na iyan!

Sa video na ito:
✅ Ano ang ibig sabihin ng milimetro ng ulan
✅ Paano gumagana ang rain gauge
✅ Kailan nagiging red warning ang ulan

Umuulan ba sa inyo ngayon? I-comment ang lugar ninyo! 👇

Laging makinig sa PAGASA kapag malakas ang ulan. I-follow ang Anong Sukat para sa susunod na episode: Celsius o Fahrenheit? 🌡️''','#Ulan #PAGASA #RainGauge #Panahon','Subukan: ilang litro ang babagsak sa bubong na 50 metro kuwadrado kapag 10 mm ang ulan? 🌧️ (Sagot: 500 litro)','One millimeter of rain: is that a little? 🌧️ On every square meter, it is one full liter of water! See how a rain gauge works and when PAGASA raises a red warning. Is it raining where you are?','Umuulan ba sa inyo ngayon?','Ano ang milimetro ng ulan, paano gumagana ang rain gauge, at kailan nagiging red warning.')}
assert 33/1.65==20 and 50*10==500
o=['ANONG SUKAT: DESCRIPTIONS AND HASHTAGS, EPISODES 6 TO 10','','Copy the title and the description with hashtags into each Reel. After posting, add the pinned comment.','']
for n,(sl,t,d,h,p,en,q,ds) in D.items():
    k=f'EP{n:02}-{sl}';H=B.format(h);assert len(H.split())==8
    o+=['','='*50,f'EPISODE {n}',f'Video file: {k}.mp4','='*50,'','REEL TITLE',t,'','DESCRIPTION WITH HASHTAGS (copy all of this)','',d,'',H,'','PINNED COMMENT',p,'','ENGLISH CAPTION (optional)',en,'']
    F=batch2.EPS[n]['facts'];S=list(dict.fromkeys(f"- {f[1][0]}: {f[1][1]}" for f in F if f[1][1]))
    open(f'exports/publishing-packages/{k}.md','w').write(f"# EP{n:02} publishing package\n\n- **Video:** `renders/finals/{k}.mp4`\n- **Thumbnail:** `renders/thumbnails/{k}.jpg`\n- **Reel title:** {t}\n\n## Filipino caption\n{d}\n\n## English caption\n{en}\n\n## Hashtags\n{H}\n\n## Pinned comment\n{p}\n\n## Engagement question\n{q}\n\n## Description\n{ds}\n\n## Fact summary\n"+'\n'.join(f"- {f[0]} ({f[2]})" for f in F)+"\n\n## Sources\n"+'\n'.join(S)+'\n')
open('exports/captions/Anong-Sukat-Descriptions-Hashtags-EP06-10.txt','w',encoding='utf-8-sig',newline='\r\n').write('\n'.join(o))
