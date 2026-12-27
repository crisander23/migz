# How to make a new episode

1. **Pick an idea** in `episodes/`. The online sheet in `NOTES.md` is the newest list.
2. **Check the facts and laws** with real sources. Keep the links for `NOTES.md` and the on-screen source notes.
3. **Write the script** (45 to 60 seconds): hook in 3 seconds, problem, absurd twist, "Bakit ganito?", the real rule, both sides, "Payag ka ba?" Get the owner's OK before using any voice credits.
4. **Make the voice** in ElevenLabs (voice only). Measure when each phrase starts and ends.
5. **Build the scenes.** Copy `blender3d/episode_template.py`, reuse the people from `lib.py` and the places from `sets.py`, and match the shots to the voice times.
6. **Preview first:** two frames per shot, joined with `sheet.py`. Fix hidden hands, blocked signs and text that is hard to read.
7. **Render the final frames** at 864x1536, 24 fps, two renders at once at most on a 4 GB graphics card.
8. **Make the video from the frames:**
   `ffmpeg -framerate 24 -start_number 0 -i out/f%05d.png -vf "scale=1080:1920:flags=lanczos,unsharp=5:5:0.5" -c:v libx264 -crf 15 -pix_fmt yuv420p scenes.mp4`
9. **Add sound and captions.** Beat at 66 BPM (`music.py` shows how), music off for the punchline. Caption style is in `STYLE-GUIDE.md`.
10. **Check the export:** length, no black frames, captions on time, sound level. Then listen to it once from start to end.
11. **Post** with the AI label on. Update the episode status.

## Lessons learned
- Keep the project in a short folder path. Blender fails in very long ones.
- To change a finished video, make only the new or changed part.
- In Sandesk, a sleeping editor tab can stall the export. Reload the tab and export again.
- Put the spelling of names in captions **and** props (Migz, with a Z).
