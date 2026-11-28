# El Tío Efra — editing videos for social media

Video editing company. Client: **El Tío Efra** (political content in Colombia, opinion). Each delivery goes in a
dated folder `AAAA-MM-DD-tema/` with the final MP4, screenshots (`momentos*.png`), `transcripcion*.txt` and
`proyecto/`. Reply to the user in Spanish.

## Client editing rules (learned from notes — mandatory)

1. **Very fast hook (≤ 2 s).** Open with the strongest line of the video (flash-forward), a full-frame photo and a big
   headline from frame 0. Nothing "settles": motion, title and a hit sound at 0.0 s.
2. **Voice always present, no pauses.** Cut every pause > 0.12 s down to a ~0.10 s breath, speed up 1.08× (atempo,
   same pitch). Remove laughter, babbling, filler words, false starts and repetitions. Check by re-transcribing the cut:
   not a single word lost.
2b. **No repeated words or phrases.** If the client repeats a subject or phrase in close succession (e.g. "los colombianos
   nos preguntamos… porque los colombianos reclamamos"), cut the second one when the sentence still reads well ("porque
   reclamamos"). Find the cut point by the energy dip and confirm by transcribing just the join.
3. **Precise cuts**: by audio energy (not by Whisper timings, which stretch words). If there's an unexplained
   gap, transcribe that stretch on its own (it was a "jajaja" once).
4. **Word-by-word subtitles**: uppercase, Inter Display Black 84 px, black outline, the word being spoken in
   yellow #FFD400; max 3 words / 16 characters per group; margin between words `.22em` (with less they stick together
   when the word scales). Over the chest, never over the face. Fix names: Lafaurie, Espriella, Petro, Cabal, Cepeda.
5. **Something on screen every 2–4 s**: full-frame photos with Ken Burns + whip-zoom on entry, labels, stamps
   (DESINFORMACIÓN / «NI PELIGRO» / ENEMIGO POLÍTICO), ✔→✖ lists, quotes, versus, a camera punch-in on the strong phrases,
   a short yellow flash on every cut, shake on the hits. Palette: navy #060C20, yellow #FFD400, red #E4002B,
   blue #0038A8 (Colombian flag). Fixed "EL TÍO EFRA · OPINIÓN" tag at the top and a tricolor progress bar.
6. **A sound effect on EVERY on-screen change**: whoosh (image change), hit (stamps, hook, close), pop (labels),
   swipe (rows/text sliding in), light thump (camera punch-in), rising build-up before big moments, buzz when something
   turns to ✖.
7. **Dramatic music** under the whole video (D minor, strings + drums, builds in the second half), ~16 dB under the voice
   with sidechain. Final mix −14 LUFS, peak ≤ −1 dBFS.
8. **Closing card** 3 s: date/call to action + "SÍGUEME Y COMPARTE" + "El Tío Efra" (or "¿Y tú qué opinas? COMENTA").
9. **Content**: the client writes and is responsible for their political opinion, attacks, criticism and images. We don't
   censor their words in the subtitles. If the client sends a news clip, it goes in as a card ("LA REVELACIÓN") over a
   blurred background of the clip itself, with its own branding visible.
10. Safe zones 9:16: important text between y 250 and y 1500, left margin 70 px, right 130 px.

## Workflow (tools in `herramientas/`)

Everything runs in the cloud environment "El Tio Efra EDITOR" (HyperFrames, yt-dlp, remotion, video-use installed in
`/opt/video-tools`; Hugging Face allowed for the local Whisper model). **Don't use ElevenLabs.**

1. Clean audio (`highpass, afftdn, EQ 250 −3 / 3.2k +3, deesser, compressor, loudnorm −16`) → `X_clean.wav` and its
   energy envelope `X_clean_db.npy` (10 ms).
2. Transcribe with `herramientas/tx.py Systran/faster-whisper-medium audio16k.wav words.json`
   (`HF_HUB_DISABLE_XET=1` the first time to download; then `HF_HUB_OFFLINE=1`).
3. `plan.json` with segments `[source, start, end, label]` (hook first) → `herramientas/cutplan.py DIR` produces
   `cut.mp4` (1080×1920, clean voice, no pauses, 1.08×) and `sections.json`. Landscape clips go as a card.
4. Re-transcribe `cut.mp4` → `words.json`; `herramientas/build3.py DIR` (style in `style3.css`) builds
   `public/index.html` (HyperFrames + GSAP) anchored to words, and `cues.json` for the effects. Base video with a
   3 s `tpad` for the closing card.
5. Check that no subtitle has a duration ≤ 0 (Whisper gives words zero duration; `build3.py` already fixes it) and that
   none overlap. `hyperframes check` (0 errors) → `hyperframes snapshot --at ...` and LOOK at every key moment (faces covered,
   photo crops, words stuck together) → `hyperframes render . --workers 4`.
6. `herramientas/audio_synth.py DIR cues.json` → `music.wav` + `sfx.wav`; mix with sidechain (music −1 dB, ratio 4;
   sfx −8 dB), loudnorm −14, limiter; check blackdetect and ebur128.
7. Copy to the dated folder, commit and push to the working branch, send the MP4 to the user.
