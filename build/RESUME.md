# How to continue (saved 29 Dec 2026, 03:35)
User said (29 Dec): no more samples, build the full video directly. Voice = Aiden (Qwen3-TTS), one steady tone per chapter, intense only for Pochita's heart and Frieren's funeral. No fake laughs or sighs.
All steps skip finished files, so they can be run again safely. Run from the documentry folder with voice/.venv/Scripts/python.exe.
1. Narration, 26 parts: `cd voice/qwen; BEATS=chunks.txt ../.venv/Scripts/python.exe say.py full aiden 5 0-25 cpu >> full.log` (about 15x real time; run nothing heavy beside it)
2. `build/align.py` (word times, build/al). 3. `build/timeline.py` (voice_raw.wav, timeline.json, deliver/2027-anime.srt)
4. `build/render.py 0 174` (GPU, build/shots/NNN.mp4). Transitions tested 29 Dec (all work; glass fixed). 5. `build/mix.py` (stems + mix.wav). Tested 29 Dec: a wrong shot name fixed; effects, voice and output stages run. Colab package in colab/ runs steps 2-6.
6. `build/join.py` (joins shots + mix, -14 LUFS, checks length). Then check frames and sync. Release dates rechecked 29 Dec: no changes.
7. Reelsmith project proj_q6iR0M6V3v "2027 Anime - Main Video 2" (16:9, empty): import shots, voice, music, effects. An empty first copy may also exist.
8. Deliver: MP4, srt, sources list, 5 titles, 3 thumbnail concepts, description with chapters and AI-voice/own-music note, 4 vertical Shorts.
STATUS 29 Dec 21:15: Colab render is back (colab/out) and checked. `build/remix.py` made deliver/2027-anime.mp4 (same picture, effects kept under the voice). deliver/youtube.md has titles, thumbnails, description, sources.
LEFT: (a) user listens, especially to the funeral at 8:34 (part 22, fast: 192 words/min); (b) step 7, needs a NEW Claude session started while Reelsmith is open, or only get_project_summary is offered. Do not use "Untitled video 8"; (c) 4 vertical Shorts, after the user is happy with the main video.
Label fixes, done in assets.csv: bluebox/s3_og is Season 2 art; chainsaw/portal2 is Reze Arc movie art.
