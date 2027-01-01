# Master production log

## 2026-12-24
- Created the project structure and manifest.
- Batch 1 (EP01–EP05): research, scripts and storyboards written. Waiting for approval.
- EP04: the mass-versus-weight statement still needs a citation.
- Sources were checked through search extracts, not by opening the full pages.

### Blockers
- No approved Zed-Dee design found.
- The `cartoon-3d-short` skill is not installed in this session.
- ElevenLabs sign-in is incomplete.
- `D:\Zed-Dee-Explorer` is on the owner's computer, which is not connected. Files are kept in this repository.

### Tools here
FFmpeg with H.264 and AAC is available. Blender is not. Proposed alternative: Three.js in headless Chromium, assembled with FFmpeg. Not yet tested.

### Update: no avatar
- Owner removed Zed-Dee. Batch 1 scripts and storyboards were rewritten as explainers without a host. The character blocker is closed.
- Branding now uses the page name, Anong Sukat.
- Look test rendered: `renders/previews/EP03-scene3-look-test.mp4`, 14 s, 1440 x 2560, 30 fps, silent. Three.js in headless Chromium with FFmpeg works, at 278 ms per frame.
- To render: `npm install` in `tools/render`, then `node render.js ep03-s3.html out.mp4 14 2`.

### EP03 finished
- First complete episode rendered. Waiting for the owner's final check before the same process is used for the other episodes.

### Batch 1 rendered
- EP01, EP02, EP04 and EP05 rendered; with EP03, all five Batch 1 videos exist. Waiting for the owner to listen to them.
- Shared scene code is in `tools/render/core.js`; timing is in `cues.json`. To rebuild: `full.sh EP SECONDS`, then `audio2.py`, then join with FFmpeg.
- EP04's mass-versus-weight fact now cites NASA. EP02's 1959 agreement still rests on a secondary source.
- 2026-12-24: Batch 2 (EP06-EP10) research, scripts, storyboards and fact checks written. Facts checked from search extracts, not full pages. Waiting for creative approval and a credit limit. Free estimate: EP06 311.5 credits for 623 characters; the batch is 3,073 characters, about 1,537 credits for one take. No credits spent.

### Batch 2 rendered
- EP06 to EP10 rendered at 1440 x 2560, 30 fps. Format, black frames, loudness and sampled frames checked. Waiting for the owner to listen.
- Narration used 1,536 credits; 24,190 of 31,790 left.
- Timing comes from `tools/render/timing2.py`; captions and packages from `tools/publish2.py`.
- Weaker sources: Challenger Deep depth, Mount Apo height and PAGASA warning levels rest on secondary pages.

### Batches 3 and 4 written (EP11 to EP20)
- 2026-12-25: Research, scripts, storyboards and fact checks written. Facts checked from search extracts, not full pages. Waiting for creative approval and a credit limit.
- Free estimates: EP17 331.5 credits, EP18 275; all ten are 6,003 characters, about 3,002 credits for one take. No credits spent.
- Balance read 8,408 of 31,790 used (23,382 left). That is 808 more than after Batch 2; no generation for this project was run in between.
- Weaker sources: EP12 stopping distances and Usain Bolt's speed, EP11's minus 40 point (also recomputed).

### Practical test Reel (floor tiles)
- 2026-12-27: At the owner's request, reviewed the public Reels tab of Sukat ni Ymat (home planning, 186,578 followers) for format ideas. Its figure, colours and tagline are not to be copied.
- Script written: `episodes/PRACTICAL-01-Floor-Tiles/SCRIPT.txt`, from `tools/practical01.py`. Waiting for approval. No credits spent. EP11 to EP20 are still waiting for approval.
- 2026-12-27: Owner approved the script and up to 1,100 credits. One take recorded (526 credits), no retake. Scene: `tools/render/p01.html`, timing key 101 in `cues.json`.
- Final: `renders/finals/PRACTICAL-01-Floor-Tiles.mp4`, 95.4 s, 1440 x 2560, 30 fps, H.264 and AAC, -15.8 LUFS, peak -4.2 dBFS. No black frames, no freeze of 2 s or more. Frames sampled across the whole video and at every join were viewed. Nobody has listened to the audio yet.
- Thumbnail in `renders/thumbnails`, upload text in `exports/captions/Anong-Sukat-Floor-Tiles-Reel.txt`.
- EP11 to EP20 are still waiting for approval.

### Arki-Boy version of the floor tiles Reel
- 2026-12-27: Owner chose a new page name (Arki-Boy) and look: black CAD-style 3D drawing that turns realistic once it is built, serious thinking music, firmer teaching voice. Owner also asked to install and use the Blender Motion Graphics Skill (Seif Hashish, MIT, commit 59b40dd). Its scripts were read first: no network access, no credentials, nothing runs by itself, no hidden characters. Installed in `.claude/skills/blender-motion-graphics`.
- Narration retaken with the approved words and new delivery tags: 570.5 credits. Total for this Reel 1,096.5 of the 1,100 approved.
- Final: `renders/finals/PRACTICAL-01-Floor-Tiles-ArkiBoy.mp4`, 97.1 s, 1440 x 2560, 30 fps, H.264 and AAC, -14.6 LUFS, true peak under -1 dBTP. No black stretch, nothing still for over a second, no unwanted flashes. The skill's checker marks the first frame as dark; that is the black theme. Frames across the whole video, the ending and the joins were viewed. Nobody has listened to the audio yet.
- The earlier Anong Sukat version is kept unchanged.
- Thumbnail: `renders/thumbnails/PRACTICAL-01-Floor-Tiles-ArkiBoy.jpg`. Upload text: `exports/captions/Arki-Boy-Floor-Tiles-Reel.txt`.
- EP11 to EP20 are still waiting for approval.

## Arki-Boy floor tiles Reel, version 2 (2026-12-27)
- Owner asked for English numbers and units, upbeat but serious music, and research-based facts.
- Script written: `episodes/PRACTICAL-01-Floor-Tiles/SCRIPT-ArkiBoy-v2.txt` (sums checked by `tools/arki/script_v2.py`). WAITING FOR APPROVAL.
- Changed claims: diagonal extra is now 15 to 20 percent (was 15); added measured site waste of 2.5 to 8 percent; added the PS mark / ICC sticker check from DTI DAO 20-09.
- New theme written with the sound kit, no credits used. Sample sent. Nobody has listened to it yet.
- Free quote for one voice take: 646 credits. Nothing recorded; no credits spent on version 2.
- Owner asked for at least five music options. Six written with no credits (`tools/arki/music_options.py`): 1 Pulso 112 bpm, 2 Grid 126, 3 Head Nod 100, 4 Blueprint 132, 5 Solve It 108, 6 Gong at Kawayan 104. Comparison video sent; choice WAITING FOR APPROVAL. Levels, balance and timing measured; nobody has listened yet.
- Owner then asked for a silent but serious background, like a drop in the ocean. Three quiet versions written with no credits (`tools/arki/ocean.py`): 1 Patak, 2 Alon, 3 Lalim. The drops fall between sentences, about 11 dB under the voice. Comparison video sent; choice WAITING FOR APPROVAL. Measured, not listened to.
- Owner chose music 1, Patak, and asked for coin-drop sounds with different notes on the animation. Written with no credits (`tools/arki/coin_score.py`) and put on the full current Reel as a preview (old narration). Checked: notes in tune, coins within one frame of the movement, voice 10 dB or more above the coins. Not listened to. Script and new credit limit still WAITING FOR APPROVAL.
- Owner repeated that figures, numbers and units must be in English. Screen text, labels, captions and the final list changed to English in a new page (`tools/render/a02.html`, timing in `tools/arki/a02_clock.py`), with a new tile-waste chart and the PS mark / ICC sticker scene. Twelve still frames checked. Timing is an estimate until the narration is recorded. No credits used. Recording still WAITING FOR APPROVAL (one take 646 credits, limit asked 1,300).
- Owner approved the recording (up to 1,300 credits). One take recorded: 646 credits, balance 17,404. The 42 spoken pieces match the script in order and length; nobody has listened to it yet.
- Owner clarified: Taglish video, not full English; English only for figures, numbers, units and operations. The narration already follows this. Screen labels that were too English changed to Taglish.
- Clock rebuilt from the measured recording (102.1 s). Sound mixed with Patak and coins (`tools/arki/coin_score2.py`): phrases placed within 3 ms, voice 11 to 19 dB over the coins, -14.3 LUFS. Full video IN PROGRESS (rendering).
- Version 2 rendered: `renders/finals/PRACTICAL-01-Floor-Tiles-ArkiBoy-v2.mp4`, 1440x2560, 30 fps, 102.1 s, H.264/AAC, -14.3 LUFS, no black or frozen parts; frames checked by eye across the whole length. Thumbnail of version 1 still fits and is reused. Audio not listened to.
- Owner wrote "im ok with the second to the last mp3 version". By date that is `full-firm.mp3`, which still says most numbers in Tagalog; the newest is `full-english.mp3`. Both sent for comparison; voice choice WAITING FOR APPROVAL. Version 2 uses the newest.
- Owner chose a new voice, Ramon - Steady and Heartfelt. One take recorded inside the same 1,300 limit: 652 credits (1,298 used), balance 16,752. All 45 spoken pieces match the script in order; nobody has listened to it yet.
- Because a new recording was needed, the last words that were too English changed too: length/width to haba/lapad, floor area to sukat ng sahig, extra to plus, requirement to kailangan (`tools/arki/script_v3.py`). Sound: phrases within 3 ms, voice 10 to 16 dB over the coins, -14.8 LUFS.
- Version 3 rendered: `renders/finals/PRACTICAL-01-Floor-Tiles-ArkiBoy-v3-Ramon.mp4`, 1440x2560, 30 fps, 103.6 s, H.264/AAC, -14.8 LUFS, no black or frozen parts; frames checked by eye across the whole length. Thumbnail of version 1 reused. Audio not listened to; owner to check. Sent to the owner.
- 2026-12-28: owner asked for a new story shape: hook, problem, solution, problem, solution, what-if problem, solution, then the finished house. Version 4 script written (`tools/arki/script_v4.py`, `SCRIPT-ArkiBoy-v4.txt`), same checked facts. WAITING FOR APPROVAL. Nothing recorded, no credits used.
- 2026-12-28: owner asked for the same story shape on another topic. Practical Reel 2, paint for a room, researched and written (`tools/arki/script_p02.py`, `episodes/PRACTICAL-02-Room-Paint/SCRIPT.txt`). Coverage, coats and drying time read on the paint maker's own page (owner allowed boysen.com.ph on the environment); the peeling claim rests partly on search extracts. Sums checked by code: 30.4 sq m of wall, 5 L primer, 9 L paint. WAITING FOR APPROVAL. Nothing recorded, no credits used. The version 4 tiles script is also still waiting.
- 2026-12-28: owner approved the room paint script and up to 1,140 credits. One take recorded in Ramon's voice: 568 credits, balance 12,700. All 38 spoken pieces match the script in order; nobody has listened to it yet. Scenes, coin drops and a whole 3D house built (`tools/render/p02.html`, `tools/arki/house.py`). Video IN PROGRESS (rendering).
- Room paint, check on screen: rounded door and window areas (1.6 and 1.5) did not add up to the 30.4 shown, so the exact 1.64 and 1.54 are used.
- 2026-12-29 (UTC): room paint Reel rendered: `renders/finals/PRACTICAL-02-Room-Paint-ArkiBoy.mp4`, 1440x2560, 30 fps, 87.3 s, H.264/AAC, -14.8 LUFS, no black or frozen parts; captions within 0.05 s of the voice, voice 13 to 15 dB over the coins; frames checked by eye across the whole length. Thumbnail and caption file made. Audio not listened to; owner to check. 568 of 1,140 credits used.
- 2026-12-29: owner approved the version 4 tiles script and up to 1,060 credits. One take recorded in Ramon's voice: 528 credits, balance 11,604. The spoken pieces match the 37 phrases in order.
- Version 4 rendered: `renders/finals/PRACTICAL-01-Floor-Tiles-ArkiBoy-v4.mp4`, 1440x2560, 30 fps, 84.3 s, H.264/AAC, -14.8 LUFS, no black or frozen parts; captions within 0.05 s of the voice, voice 11 to 17 dB over the coins; frames checked by eye across the whole length. New ending: the whole house, then in through the bedroom window to the tiled room (`tools/arki/house_to_room.py`, all pictures by `tools/arki/render_a04.sh`). Own thumbnail and caption file. Audio not listened to; owner to check.
- 2026-12-29: owner asked for the next content. Practical Reel 3, hollow blocks for the same room, researched and written (`tools/arki/script_p03.py`, `episodes/PRACTICAL-03-Hollow-Blocks/SCRIPT.txt`). Sums checked by code: 30.42 sq m of wall, 381 blocks, 400 with 5 percent extra. Free quote: 598 credits for one take; limit asked 1,200. WAITING FOR APPROVAL. Nothing recorded, no credits used.
- 2026-12-29: owner approved the hollow blocks script and up to 1,200 credits. One take recorded in Ramon's voice: 598 credits, balance 11,006 (no unexplained use this time). The spoken pieces match the 42 phrases in order.
- Hollow blocks Reel rendered: `renders/finals/PRACTICAL-03-Hollow-Blocks-ArkiBoy.mp4`, 1440x2560, 30 fps, 93.4 s, H.264/AAC, -14.7 LUFS, peak -1.7 dBFS, no black or frozen parts; captions within 0.05 s of the voice (the last phrase is shown as the headline on purpose), voice 14 to 18 dB over the coins; frames checked by eye across the whole length. Ending: the finished house, a scan that shows its blocks and steel, then the finished house again (`tools/arki/house_xray.py`, all pictures by `tools/arki/render_p03.sh`). The 400 blocks are for the 4 x 3 m room only, and the ending says so on screen. Thumbnail and caption file made. Audio not listened to; owner to check.
- 2027-01-02: owner asked for another paint topic. Practical Reel 4, white roof paint for a cooler house, researched and written (`tools/arki/script_p04.py`, `episodes/PRACTICAL-04-Cool-Roof/SCRIPT.txt`). Sums checked by code for the 3D house (8 x 6 m, 50 cm eaves): 67 sq m of roof, 11 L primer, 18 L white. Quote: 1,277 credits for one take; the 50 percent connector discount has ended, so a take now costs about twice as much. WAITING FOR APPROVAL. Nothing recorded, no credits used.
- 2027-01-02: owner asked for the paint yield computation in the cool roof Reel. Added to solutions 2 and 3: 67 x 2 / 30 = 4.5 cans x 4 = 18 L white; 67 / 25 x 4 = 10.7, so 11 L primer. Script is now 1,579 characters. WAITING FOR APPROVAL. Nothing recorded.
- 2027-01-02: owner asked for an engagement ending and a follow line in the cool roof Reel. Part 8 now asks the roof color, then comment, save and follow. WAITING FOR APPROVAL. Nothing recorded.
- 2027-01-02: owner approved the cool roof script (paint yield and follow ending included), limit 1,750 credits. One take of Ramon recorded, 1,711 credits, 6,010 left. No retake without asking.
- Cool roof Reel rendered: `renders/finals/PRACTICAL-04-Cool-Roof-ArkiBoy.mp4`, 1440x2560, 30 fps, 122.2 s, H.264/AAC, -14.7 LUFS, peak -1.7 dBFS, no black parts, two short still holds (1.5 s and 1.8 s) while a sum is on screen; captions within 0.05 s of the voice; frames checked by eye across the whole length. All house pictures by `tools/arki/render_p04.sh`, orbit by `tools/arki/house_roof.py` (white roof, tinted by the page for the other colours). Thumbnail and caption file made. Audio not listened to; owner to check. WAITING FOR THE OWNER'S REVIEW.
