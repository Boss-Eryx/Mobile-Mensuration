# Brand guidelines

- **Series:** ANONG SUKAT: MEASURE THE WORLD
- **Tagline and end card:** EXPLORE. DISCOVER. BE AMAZED!
- **Look:** 3D objects on a bright yellow background, white table, red measurement lines. No host or avatar.
- **Voice:** warm, playful Filipino adventure storyteller
- **Accuracy:** label exaggerated visuals as illustrations; show units with every number
- **Hashtags:** #AnongSukat #MeasureTheWorld #ExploreDiscoverBeAmazed #AmazingFacts #ScienceForEveryone #EducationalReels #LearnSomethingNew
- **Colors:** yellow #FFC91F, ink #17211C, red #D8321F, white. **Fonts:** Archivo Black, Archivo.

## ARKI-BOY (new page name and look, chosen by the owner on 2026-12-27)
Used so far for the floor tiles Reel. Episodes 1 to 10 still carry the Anong Sukat look above.

- **Look:** near-black drawing space with a perspective grid, glowing CAD lines, dimension lines, a crosshair and a command line. The object is drawn first, then built, then shown as a realistic 3D render.
- **Colors:** background #06080A, lines #E9F2F3, yellow #FFC82E for the brand and highlights, cyan #35D0FF for glass and tiles, green #4BE08A for correct answers and dimensions, red #FF5240 for mistakes. **Fonts:** Chakra Petch, JetBrains Mono.
- **Music:** Patak (chosen by the owner, 2026-12-27): single water drops and a very low tone, almost silent, no beat. Drops fall in the pauses between sentences and one deep drop lands on the reveal. `tools/arki/ocean.py`. The first Reel uses older slow thinking music.
- **Animation sound:** coins that drop with a different note on every movement (owner's request, 2026-12-27; preview waiting for the owner's OK). Counting climbs up the notes, a mistake falls two low notes, a correct answer rises two notes, furniture lands with a bounce, and one coin settles under the page name at the end. `tools/arki/coin_score.py`.
- **Story shape for every script (owner, 2026-12-28):** hook, problem, solution, problem, solution, what-if problem, solution, then the finished house the viewer wanted.
- **Language:** Taglish video, not full English. Tagalog sentences, with English only for figures, numbers, units and operations ("Kulang ka ng seventy-one tiles", "eighty-three divided by six"). Labels and captions on screen follow the same rule (owner, 2026-12-27).
- **Voice:** Ramon - Steady and Heartfelt (owner, 2026-12-27), read firmly, like a teacher.
- **Facts:** research-based. Open and read the source, list it with its limits in the script, and name trade advice as advice.
- **People:** no host or avatar. The page should not call itself an architect or offer architectural services unless a licensed architect is behind it (Republic Act 9266; exact section still to be checked in the official text).
- **Closing line:** Kuwentahin natin! **Hashtag:** #ArkiBoy
- **How it is made:** `tools/render/a01.html` (drawing), `tools/arki/room.py` (Blender room), `tools/arki/orbit.py` (camera move), `tools/arki/a01_score.py` (voice, music, sounds). Uses the Blender Motion Graphics Skill by Seif Hashish (MIT) in `.claude/skills/blender-motion-graphics`.
