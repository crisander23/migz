# Notes

## Decisions
- Page name: **Payag Ka Ba?** Main character: **Migz** (Miguel). MIGZ = May Isip ang Gen Z.
- Middle question: "Bakit ganito?" Last line, always: "Payag ka ba?" Nothing comes after it, not even a teaser for the next story.
- Do not use "Member in Good Standing" as a meaning for the name.
- Humor first, but educational. Relatable: real situations Filipino families know, in every scene. Painterly 3D, not plain 2D. ElevenLabs for voice only.
- When changing a finished video, make only the missing parts.
- Do not put videos on GitHub. Finished videos and the clean scenes (no sound or subtitles) are kept in the owner's Google Drive. GitHub is the memory of how we make them: guides, notes, code, voices and pictures.
- Do not mention other episode numbers in the spoken script. Each video should work by itself.
- Characters are fictional. No real politicians or parties.

## Episode 1: Civil Service Muna (done, 1:38)
Checked facts and sources:
- Passing score 80: https://mb.com.ph/2026/05/05/march-2026-civil-service-exam-results-are-out-csc
- Honor graduate eligibility: https://csc.gov.ph/special-eligibilities/honor-graduate-eligibility
- Bar and board eligibility: https://csc.gov.ph/special-eligibilities/bar-board-eligibility
- Qualifications of elected officials: https://www.rappler.com/newsbreak/iq/108837-qualifications-philippine-elective-positions
- Supreme Court, G.R. No. 157870 (about senators): https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/1/47712

## Episode 15: Asa sa AI (idea, facts started)
- Tone: do not glorify AI ("huwag santuhin"). Show benefits and risks, and say the video had help from AI.
- Water joke: estimates per question vary a lot. Google says about 0.26 mL for a median Gemini text prompt; a university study estimated about half a liter per 5 to 50 ChatGPT questions, including power plants, and that figure is disputed.
- Sources: https://gizmodo.com/how-much-water-does-ai-use-2000651905 and https://www.tomshardware.com/news/just-five-chatgpt-queries-can-use-16oz-of-water-say-researchers

## Next
- Episode 2, "Bakit Migz?": video finished on December 27, 2026 (1:24), posted on December 27, 2026: https://www.facebook.com/reel/1501608071942887/ Files: `blender3d/ep2.py`, `ep2_voice.py`, `ep2_music.py`, and the `ep2/` folder. Facts: RA 6713, Sec. 4 and 5(a), https://lawphil.net/statutes/repacts/ra1989/ra_6713_1989.html
- Episode 3, "Libre Kung Kailan Matanda": video finished on December 27, 2026 (1:42), not posted yet. Thumbnail: `thumbnail/libre-kung-kailan-matanda-thumbnail.png` (`ep3_thumb.py`, `ep3_thumb_design.py`). The owner cut the teaser, so it ends on "Payag ka ba?" (`END` in `ep3/subtitles.py`); shots 22 to 24 are not used. Files: `blender3d/ep3.py`, `ep3_voice.py`, `ep3_music.py`, `ep3_screen.png`, and the `ep3/` folder. The cinema lobby (MMFF 2026) was added later as shot 25: it is numbered from 200 seconds and goes in after frame 195. Shot 26 (numbered from 300 seconds) adds 2 seconds of blurry screen after frame 259 for Lolo's line. Later voice, sound and subtitle times move by 8, then 2 more seconds in their own scripts. ElevenLabs flows: Lolo `RHMjIWncHF9MgBDn32fL`, Migz `zeVhd02d0wPz2N8FoHfl`, narrator `9OS5qNkwjNWGZ5AmASin`.
- New Year special, "Bilang ng Daliri" (no episode number): video finished on December 28, 2026 (0:56), not posted yet, best posted by December 30. First video with the new HD look. Files: `blender3d/newyear.py` (14 shots, each with its own clock), `newyear_voice.py` (shot lengths and line times, writes `newyear/times.json`), `newyear_music.py`, `newyear_thumb.py`, `newyear_thumb_design.py`, and the `newyear/` folder. Facts: DOH count as of December 28, 2026, sources in Notion. New characters: Tito (`tito()`, three fingers on the bandaged hand, so eight in all) and Tita. New set: `kalye()`, a night street with parols and fireworks. ElevenLabs flows: Migz `tBgfVtn3VXHHfF8Yn6W9`, narrator `9uamLhxDzTzGsFwQ9zKH`.
- Episode 4, "Fresh Grad": video finished on December 28, 2026 (1:24), not posted yet. First story-style episode: no "Quick lesson", the facts are inside the scenes. Migz applies as a junior software developer. Files: `blender3d/ep4.py` (22 shots, each with its own clock), `ep4_voice.py`, `ep4_music.py`, `ep4_thumb.py`, `ep4_thumb_design.py`, and the `ep4/` folder. Facts: 978,000 unemployed aged 15 to 24 (PSA, June 2026, https://mb.com.ph/2026/08/06/fresh-graduates-struggle-as-june-unemployment-rises-to-259-million) and free documents for first-time jobseekers (RA 11261, Sec. 3 to 5, https://lawphil.net/statutes/repacts/ra2019/ra_11261_2019.html). New helpers: `grad()` (toga), `hr()`, `idcard()`, `stamp()`, `coin()`, `piggy()`, `laptop()`, `pancit()`, `tarp()`, `necktie()`, `araw()` (sunny street), `kusina()` (night kitchen). ElevenLabs flows: Migz `MAsuzVaRHerYJcaB1eyH`, narrator `aT8rdG8wnzlHdhqnn33g`.
- After that: Episode 5, Valid ID.
- Pick topics that are relevant to current news, not only the next one in story order.
- Check the laws and facts for each new episode before writing its script.
- Check that the page name is free on Facebook, Instagram and TikTok.
- Check ElevenLabs' terms before earning money from the page (the Free plan may not allow it).
- Ideas, scripts and captions are now in Notion. Links are in `NOTION.md`. The old online sheet is no longer used.

## Voice options (Filipino, ElevenLabs)
Narrator now: Trisha `dnAENevCsYcH48CLVbqv`
- **Migz (chosen 2026-12-27): Luigi `XfrpynvzEP8gcG1UgOVl`**. Tested, not chosen: Papacoy `4RDo9HA0CfaEBwutX76M`, Pio `StymX0JUYNoafvGtCcXl`
- Boy Pangako: Pochology (advertising) `nOb2lRcB6wsTSNTLQpYD`, KC Reporter `9Qmq8ehdDs5SgKM9cEj0`
- Nanay: Madam Elena `weVwDdxLoyB3VGk2p4zu`, Waray Upay `OQLeOSMsa3UYmeXkp8d5`
- **Lolo (chosen 2026-12-27): our own designed voice "Lolo (Payag Ka Ba?)" `roNyGzxA4KfHpGdGCyqV`**, saved in the owner's ElevenLabs account. Tested, not chosen: Ramon `amWkAwuLby5AbYoVjuYw`, Ka Banong `WZd8e87fsUNYiVqxcNJV`, Ka Bano `FqzpprRtd23J6Gxvyciz`
- Other narrators: Camille `BtcCEANLn920ZIoN9grW`, Nene `6LW3c1KIrbSiLq6DZ0tr`, Kalbong Pinoy `Y4fj21seM9UBKpHrz28R`
