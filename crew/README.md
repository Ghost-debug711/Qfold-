# QFold • Alert Crew

This folder rebuilds the 30-second Off at Six and 60-second Creator Day revisions. Both are vertical, 30 fps, H.264 with stereo AAC. The animation depicts a fictional food creator using a stylized version of the QFold workspace. AI-generated stills and simulated post results are part of the ad. The project does not call social APIs or publish anything.

## Render locally

Linux with Chromium on PATH, FFmpeg with libx264 and AAC, ffprobe, Bash, and Python 3.11+.

    python -m pip install numpy scipy playwright
    python make.py frames30 frames60 proof30 proof60
    python make.py cover master30 master60
    bash finish.sh
    python check.py 30
    python check.py 60

The proof and master intermediates are silent. finish.sh writes QFold-Crew-30.mp4 and QFold-Crew-60.mp4, plus their Android copies. Regenerate just the audio with bash finish.sh audio, then use bash finish.sh short or bash finish.sh long to mux and compress a cut. check.py validates the stream lengths, frame counts, front-loaded MP4 index and audio presence at the three alert cues. Inspect FFmpeg's true peak and integrated loudness in the finish log.

## Edit

- bots.js defines the colors, shapes, blinking and switches. Pip marks new comments, Orbit marks agent activity and manual reminders, and Bloom marks publication. These match the defaults in desk/static/studio.js and the character designs in desk/static/studio.css. The ad uses switches as a visual shorthand for choosing alerts. In the app you select a character or Off for each event.
- timing.js maps the two cuts to the animation. The crew sequence runs from 19.95 to 23.70 in Off at Six, and 24.60 to 28.65 in Creator Day. Change both the timing and music cues when moving the scene.
- short-art.js drives Off at Six. art.js and story.js drive Creator Day, including the agent, comment and TikTok screens. Copy, palette, phone framing and end card are set in those files.
- music.py generates the original score and effects at 48 kHz. voice() defines a short signature for each alert. cue() maps old edit times to the new cut. The script uses seeded synthesis. No prerecorded songs or paid tools are needed.
- stills holds the existing fictional creator imagery. assets holds DM Sans and Manrope with licenses. make.py embeds them locally in an offline Chromium Canvas renderer.

## Product boundaries

The bots indicate in-app activity while QFold is open. A separate connected agent can check due TikTok handoffs and notify the owner if configured to do so. Notification delivery by an external agent and live social publishing have not been verified. The ad shows a saved Instagram Reel scheduled through an authorized agent. TikTok stays a manual handoff. See TikTok.md for the developer guidance and the separate native scheduling option.
