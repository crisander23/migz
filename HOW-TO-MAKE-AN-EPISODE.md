# How to make an episode

Episodes 2 and 3 are the best examples to copy (Episode 3 has the newest helpers: signs, papers, cake, Lolo). Its files are named in each step. Run every command from the main folder of this repo.

## What you need
- **Blender 5.3.1** (portable) for the 3D scenes. Keep it and this repo in short folder paths.
- **Python** with `pip install numpy pillow openpyxl`, and **ffmpeg**.
- **ElevenLabs** connected in Claude, for voices only.
- **Notion** connected in Claude. See `NOTION.md`.
- **Sandesk Editor** for subtitles and export.

## 1. Pick the episode and check the facts
1. In Notion, open the next episode in story order.
2. Check every law, number and claim with a real source. Save the links on its captions page and set Facts to *Checked*.

## 2. Write the script
Pattern: hook in 3 seconds > problem > something absurd > "Bakit ganito?" > the real rule > both sides > "Payag ka ba?" **The video ends there.** No teaser for the next story after it.
- **Relatable but funny.** Base every joke on something that really happens to Filipino families. For each scene ask: what really happens to people here? Example: Lolo finally watches a movie for free, but his eyes can no longer see it.
- Aim for 60 to 90 seconds.
- Do not mention episode numbers out loud. Each video must make sense by itself.
- Fictional characters only. No real politicians or parties.
- Save the script on the Notion episode page. **Get the owner's OK before recording**, because recording uses credits.

## 3. Record the voices
- Model `eleven_v4`. Narrator: Trisha. Migz: Luigi. The ids are in `NOTES.md`.
- Make one recording per voice with all of that person's lines. Acting notes such as `[shy]` and `[pause]` also cost credits.
- For a mistake, record only that line again. Never repeat a full recording just to retry.
- Save the MP3s in `ep2/voice/` (use `ep3/voice/` for the next one, and so on).

## 4. Put the conversation in order
1. Make a WAV of each MP3: `ffmpeg -i ep2/voice/migz.mp3 -ar 48000 -ac 1 ep2/voice/migz.wav`
2. Copy `blender3d/ep2_voice.py`. Its list says which recording, where to cut, and when the line plays.
3. Run `python blender3d/ep2_voice.py`. It makes `dialog.wav`. These times control everything after this.

## 5. Build the scenes
- Copy `blender3d/ep2.py`, or `episode_template.py` for a simple start.
- Characters come from `lib.py`, places and props from `sets.py`.
- Each shot has a start and end time that matches the voice.
- Leave space for subtitles: no faces or signs behind them.

## 6. Preview before the full render
`blender -b --factory-startup -P blender3d/ep2.py -- out/preview 0,1,2 0.35/0.85 432 768`

This makes two small pictures per shot in seconds. Look for hidden faces, people overlapping, hands through props, and signs that are hard to read. Fix those first.

## 7. Render all the frames
`blender -b --factory-startup -P blender3d/ep2.py -- out/full 0,1,2 full 864 1536`

- Split the shots into two groups and run at most two renders at once on a 4 GB graphics card.
- An 85-second episode is about 2,000 frames and took about 25 minutes on the current PC (RTX 3050 laptop).
- If it stops, run the same command again. Finished frames are skipped.

Then make the video:

`ffmpeg -framerate 24 -start_number 0 -i out/full/f%05d.png -vf "scale=1080:1920:flags=lanczos,unsharp=5:5:0.5" -c:v libx264 -crf 15 -pix_fmt yuv420p scenes.mp4`

## 8. Add music, sounds and subtitles
1. Run `python blender3d/ep2_music.py`. The beat stops for the punchlines.
2. In Sandesk, make a new 9:16 project. Add the video, `dialog.wav`, `beat.wav` and `sfx.wav`. Volumes: voice 1.3, beat 0.16, effects about 0.42.
3. Run `python ep2/subtitles.py` to place the subtitles.
4. Keep subtitles at about 70% of the height or higher. Facebook covers roughly the bottom quarter of a Reel. If Migz holds a sign, put them near the top.

## 9. Export and check
Check the length, black frames, subtitle spelling and timing, and sound level. Then **a person must listen from start to end**, because Claude cannot hear the audio.

## 10. Make the thumbnail
1. Copy `blender3d/ep2_thumb.py` and `ep2_thumb_design.py`. The first makes the characters, the second adds the title. The commands are at the top of the first file.
2. Use 2 to 6 big words and one clear joke. Keep words and signs away from the bottom quarter, and check that it reads well when tiny.

## 11. Post
1. Copy the caption, first comment and sources from the Notion captions page.
2. Turn on the AI label and add the thumbnail.
3. Pin the first comment, and reply to it with the sources.
4. In Notion, set Status to *Posted* and add the video link.
5. Update `NOTES.md` and push to GitHub.

## Lessons learned
- **HD look (from December 28, 2026):** use `blender3d/realism.py` for new videos. Call `realism.hd()` after building a scene and `realism.focus(cam, r)` after moving the camera. It adds softer shadows, bounced light, cloth and skin texture, smooth shirts and a light background blur. For night scenes use `hd(world=1)`. About 1.4 seconds a frame with two renders. Older episodes do not use it, so they stay the same.
- On a PC with 16 GB of memory, run one render at a time in the HD look. Two at once fill the memory and the C: drive. Episode 4 took about 75 minutes for 2,009 frames.
- Keep subtitles off faces and off signs in the scene. Check every shot, not only the first ones.
- Start new videos from `ep4.py` and `ep4_voice.py`: every shot has its own clock, so changing one shot's length does not break the others.
- To add a scene in the middle later, give the new shot its own frame numbers (Episode 3's lobby starts at 200 seconds) and join it in when making the video. Finished frames stay as they are.
- Arial Black has no peso sign. `ep3.py` switches to Segoe UI Black for any text with it.
- If ElevenLabs says free generations are busy, nothing is charged. Wait a few minutes and try again.
- To change a finished video, make only the new or changed part.
- A sleeping Sandesk tab can stall the export. Reload the tab and export again.
- Sandesk drops subtitles if there is no video on the timeline yet.
- Spell Migz with a Z in subtitles **and** props.
- ElevenLabs Free plan: credit "Made with ElevenLabs". Check its terms before earning money from the page.
