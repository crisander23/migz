# Payag Ka Ba? - style guide

**Page:** Payag Ka Ba? - funny, educational Filipino social-issue stories.
**Bio:** MIGZ: May Isip ang Gen Z. Nakakatawa... hanggang sa mapaisip ka. Payag ka ba?
**Format:** vertical 1080x1920, 60 to 90 seconds, always ending with "Payag ka ba?"

## Characters
- **Migz (hero):** real name Miguel. **Job: software developer in the government.** **MIGZ = May Isip ang Gen Z.** short black hair, thick eyebrows, beard, pearl earrings, oversized white tee. Palengke vendor's child. Hardworking, tired, honest. Says "Sana all."
- **Boy Pangako (rival):** tall flat-top hair, moustache, cream barong. Dances well, promises everything.
- **Nanay:** hair in a bun, red-brown top. Tindera, warm and wise.
- **Guests:** one per topic, such as Kongreso with a name tag. All fictional, no real politicians or parties.

## Story pattern
Migz has a problem > something absurd happens > "Bakit ganito?" > the real rule, with its source > both sides > "Payag ka ba?" (always the last line)

## Look
- Stylized painterly 3D: chiseled flat face planes, brush-like textures, exaggerated proportions, bold eyebrows.
- HD look for new videos: smooth cloth shirts, soft shadows, plain walls, light background blur (`blender3d/realism.py`).
- Sets: sunlit loft, green office, red-curtain stage, blue night room.
- Wide-angle close-ups, slight tilt, slow push-in, straight cuts. Characters move in a stop-motion rhythm (12 poses a second at 24 fps).

## Colors
Yellow #f7c948, cream #fff6e3, dark #1f1a24, red #b5302a, blue #2f6b8a, green #2f8a4a

## Captions
Bold sans, cream on a dark box, key words yellow, pop animation, size 0.030 to 0.038 (big punchlines 0.042 to 0.065). Source notes: size 0.02 near the top, one line. Keep subtitles at about 70% of the height or higher, because Facebook covers the bottom of Reels.
Logo lettering: Arial Black, cream and yellow with a dark outline, tilted 3 degrees.

## Sound
- Narrator: Trisha, ElevenLabs voice `dnAENevCsYcH48CLVbqv`, model `eleven_v4`. ElevenLabs is for voice only.
- Migz: Luigi, ElevenLabs voice `XfrpynvzEP8gcG1UgOVl`, model `eleven_v4`.
- Lolo: our own voice, ElevenLabs `roNyGzxA4KfHpGdGCyqV`, model `eleven_v4`.
- Beat: 66 BPM, made in code. Levels: voice 1.3, beat 0.16, effects 0.40 to 0.45. Music stops for the punchline.

## Rules
Check facts first and show sources. Show both sides. When changing a finished video, render only the new scenes.

## Files
- `blender3d/lib.py` characters, materials, painterly filter - `sets.py` places and props - `shots.py`, `shots_add.py` episode 1 scenes - `music.py`, `music2.py` beat and effects - `logo.py`, `logo_design.py` logo
- `logo/` finished logos - `voiceover/` narration and sound
- Render: Blender 5.3.1, EEVEE, 864x1536, at most two renders at once on a 4 GB graphics card, then enlarge to 1080x1920.
- Sandesk style card: "Payag Ka Ba? - Migs 3D"
