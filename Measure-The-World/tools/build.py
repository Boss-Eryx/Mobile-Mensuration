"""Builds batch documents and the manifest. Approvals and later stages already in the manifest are kept.
Run from Measure-The-World: python3 tools/build.py"""
import csv,os,re,datetime
import batch1,batch2,batch3
EPS={**batch1.EPS,**batch2.EPS,**batch3.EPS}
T=datetime.date.today().isoformat()
assert 60%2==60%3==60%4==60%5==60%6==0 and 100%3 and 100%6
assert abs(12*2.54-30.48)<1e-9 and round(5*3.785411784)==19 and round(10/.45359237)==22 and round(50*.45359237)==23
assert 30*3<116 and 330000*.45359237//1000==149 and 150000/60==2500 and round(400*.45359237)==181 and 110*.3048>28
assert (10210-4207)/10210>.5 and 10935-8849==2086 and abs(2*10935/1500-14.58)<1e-9 and 1500*14.6/2==10950 and round(1e3*1*.001)==1
assert -40*1.8+32==-40 and round((100-32)/1.8,1)==37.8 and round(100/3.6)==28 and 42+56==98 and 44.72<50 and 10**3==1000 and 8*60/2**5==15
assert 7.4<299792.458/40075<7.6 and round(2*384400/299792.458,1)==2.6 and round(384400/2400)==160 and round(384400/12742)==30 and round(142984/12756)==11 and round(24/11.2,1)==2.1
assert 3160<1e11/31557600<3175 and round(299792.458*31557600/1e12,1)==9.5
L="""Human-Height|How Tall Are You Really?
Centimeters-Inches|Centimeters vs. Inches
One-Liter|How Much Water Is One Liter?
Kilograms-Pounds|Kilograms vs. Pounds
Sixty-Seconds|Why Does One Minute Have 60 Seconds?
Tree-Height|How Tall Can a Tree Grow?
Blue-Whale|How Big Is the World's Largest Animal?
Mountain-Height|How Do We Measure Mountains?
Ocean-Depth|How Deep Is the Ocean?
Rainfall|How Do We Measure Rainfall?
Temperature|Celsius vs. Fahrenheit
Speed|How Fast Is 100 Kilometers per Hour?
Decibels|How Loud Is a Sound?
Speed-Of-Light|How Fast Does Light Travel?
Smallest-Measurements|What Is the Smallest Thing We Can Measure?
Moon-Distance|How Far Away Is the Moon?
Earth-Sun-Distance|How Far Is Earth from the Sun?
Planet-Sizes|Which Planet Is the Biggest?
Milky-Way|How Big Is the Milky Way?
Space-Distances|How Do Scientists Measure Distances in Space?
Kilo-Of-Rice|How Much Is One Kilo of Rice?
One-Kilometer|How Far Is One Kilometer?
Cooking-Measurements|Why Does Cooking Need Accurate Measurements?
House-Measurements|How Do Builders Measure a House?
Typhoon-Measurements|How Strong Is a Typhoon?""".split("\n")
W=[(0,6,"HOOK"),(6,17,"INTRODUCTION"),(17,31,"EXPLORATION"),(31,44,"AMAZING DISCOVERY"),(44,53,"REAL-WORLD APPLICATION"),(53,60,"ENGAGEMENT AND BRANDING")]
RATE=5.6 # assumed syllables/second; replace with the measured rate of the approved voice
syl=lambda s:len(re.findall(r"[aeiou]",s.lower())) # Tagalog: about one syllable per vowel
secs=lambda s:syl(s)/RATE+.25*len(re.findall(r"[.!?]",s))
def put(p,s):
    os.makedirs(os.path.dirname(p) or ".",exist_ok=True); open(p,"w",encoding="utf-8").write(s.rstrip()+"\n")
def keep(d):
    os.makedirs(d,exist_ok=True)
    if not os.listdir(d): open(d+"/.gitkeep","w").close()
for d in "research/sources research/fact-checks shared-assets/characters shared-assets/logos shared-assets/audio-branding shared-assets/music shared-assets/visual-reference renders/previews renders/finals renders/thumbnails exports/facebook-reels exports/captions exports/publishing-packages temp".split(): keep(d)
H="Episode Number,Episode Title,Research Status,Fact Check Status,Script Status,Storyboard Status,Approval Status,Voice Status,Voice ID,Voice Cost Estimate,Assets Status,Animation Status,Audio Status,Rendering Status,Quality Control Status,Final Export Status,File Location,Errors,Last Updated".split(",")
old={r[H[0]]:r for r in csv.DictReader(open("MASTER-MANIFEST.csv",encoding="utf-8"))} if os.path.exists("MASTER-MANIFEST.csv") else {}
rows=[];over=0;tot=0
for n,l in enumerate(L,1):
    slug,title=l.split("|"); k=f"EP{n:02}"; b=f"episodes/{k}-{slug}"
    for d in "narration assets scenes animation audio renders exports".split(): keep(f"{b}/{d}")
    r=old.get(k) or {h:"NOT STARTED" for h in H}
    r.update({H[0]:k,H[1]:title,"File Location":b})
    if k not in old: r.update({"Voice ID":"","Voice Cost Estimate":"","Errors":"","Last Updated":T})
    if n in EPS:
        e=EPS[n]; S=e["scenes"]; ch=sum(len(s[0]) for s in S); tot+=ch
        need=any("NEEDS SOURCE" in f[2] for f in e["facts"])
        fc="\n".join(f"| {f[0]} | {f[2]} | "+(f"[{f[1][0]}]({f[1][1]})" if f[1][1] else f[1][0])+" |" for f in e["facts"])
        tab=f"| Claim | Status | Source |\n|---|---|---|\n{fc}\n"
        body="";sb=""
        for i,((a,z,nm),s) in enumerate(zip(W,S),1):
            t=secs(s[0]); ok=t<=z-a; over+=not ok
            print(f"{k} S{i} {t:5.1f}/{z-a}s {'OK' if ok else 'OVER'}")
            body+=f"\n## Scene {i}: {nm} ({a}–{z} s)\n\n> {s[0]}\n\nEstimated speech {t:.1f} s of {z-a} s.\n"
            sb+=f"\n## Scene {i}: {nm} ({a}–{z} s)\n\n- **Setting and action:** {s[1]}\n- **On-screen text:** {s[2]}\n- **Sound:** {s[3]}\n- **Narration:** {s[0]}\n"
        put(b+"/SCRIPT.md",f"# {k}: {title}\n\n**Angle:** {e['topic']}  \n**Status:** {r['Approval Status'] if k in old and r['Approval Status']!='NOT STARTED' else 'WAITING FOR APPROVAL'}\n\n## FACT CHECK\n\n{tab}\n**Watch out:** {e['myth']}\n{body}\n---\nNarration: {ch} characters. Timing assumes {RATE} syllables per second and must be rechecked with the real voice.")
        put(b+"/storyboard.md",f"# {k} storyboard: {title}\n\n9:16, 1440 x 2560, 30 fps, 1,800 frames. No host, avatar or characters: objects, labels and narration only. Keep text in the central safe area. End card: ANONG SUKAT / EXPLORE. DISCOVER. BE AMAZED!\n{sb}")
        put(b+"/FACT-CHECK.md",f"# {k} fact check\n\nChecked {T} through web search extracts of the pages below. The full pages were not opened, so a person should click through before publishing.\n\n{tab}\n**Misconception to avoid:** {e['myth']}")
        if r['Script Status']=='NOT STARTED':
            r.update({"Research Status":"COMPLETED","Fact Check Status":"IN PROGRESS" if need else "COMPLETED","Script Status":"COMPLETED","Storyboard Status":"COMPLETED","Approval Status":"WAITING FOR APPROVAL","Last Updated":T})
            put(b+"/production-log.md",f"# {k} production log\n\n- {T}: Research, script and storyboard written. Waiting for approval.")
        r["Errors"]=r["Errors"].replace("Zed-Dee design file missing; ","")
        r["Voice Cost Estimate"]=r["Voice Cost Estimate"] or f"{ch} characters"
    rows.append(r)
with open("MASTER-MANIFEST.csv","w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,H);w.writeheader();w.writerows(rows)
print("over:",over,"chars:",tot)
