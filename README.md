# Payag Ka Ba?

Funny, educational 3D stories about Filipino social issues, starring **MIGZ: May Isip ang Gen Z**.
Every episode ends with "Payag ka ba?"

## Continue on another PC
1. Get the project: `git clone https://github.com/crisander23/migz.git C:\migz`. Keep the path short, because Blender fails in very long folder paths.
2. Open `C:\migz` in Claude Code. It reads `CLAUDE.md` by itself. Say: *"Read the guides, then continue."*
3. For new 3D scenes, get Blender 5.3.1 (portable zip, from blender.org) and unzip it to a short path. The scenes use Windows fonts, so use a Windows PC.
4. Install the Python helpers: `pip install numpy pillow openpyxl`. Install ffmpeg too.
5. Connect ElevenLabs in Claude for new voice lines, and Notion for ideas, scripts and captions (see `NOTION.md`). Install [Sandesk Editor](https://github.com/crisander23/sandesk-editor) for the timeline, subtitles and export.
6. The WAV files are not here because they can be made again. Follow step 4 of `HOW-TO-MAKE-AN-EPISODE.md`, then run the music script. Tested on December 27, 2026 with a fresh copy: the sound of Episodes 2 and 3 came out identical.
7. Videos are not here. Finished videos are in the owner's Google Drive. New episodes do not need the old ones. To edit an old episode, download its clean scenes from the *Clean Scenes* folder in that Drive and save them as `scenes.mp4` in its folder (`ep2/`, `ep3/`).

## What is here
| Folder or file | What it is |
|---|---|
| `NOTION.md` | **Where our Notion is:** ideas, scripts and captions, and how to use it |
| `STYLE-GUIDE.md` | Characters, look, colors, captions, voice and rules |
| `HOW-TO-MAKE-AN-EPISODE.md` | Full step-by-step guide from idea to posting |
| `CLAUDE.md` | Short rules that Claude reads by itself |
| `PAGE-SETUP.md` | Page name, bio, pictures and the first post caption |
| `NOTES.md` | Decisions so far, facts already checked, what is next |
| `episodes/` | Older episode list, backup only. The current one is in Notion. |
| `ep2/`, `ep3/` | Episode 2 and 3 voices and subtitles |
| `thumbnail/` | Video thumbnails. Newest example: `ep3_thumb.py` and `ep3_thumb_design.py`. |
| `posts/` | Pictures for page posts. The exam-day cast picture is made with `examday.py`. |
| `logo/` | Profile picture, transparent logo, Facebook cover |
| `voiceover/` | Voice lines, beat and sound effects |
| `blender3d/` | Code for the characters, places, scenes, logo and music |
| `sandesk/` | Copy of the episode 1 editing project, for reference |

## Making scenes
Copy `blender3d/ep2.py` for a full episode, or `blender3d/episode_template.py` for a simple start. The commands are in `HOW-TO-MAKE-AN-EPISODE.md`.
