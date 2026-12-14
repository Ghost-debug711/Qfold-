# QFold • Creator Day

This 60-second vertical concept film follows a fictional food creator from a Friday shoot through Saturday's oat latte Reel. It includes a separately scored version of the previous 27-second film. The original was preserved. The creator, comments and publishing confirmations are illustrative. The images are generated stills. All interface graphics, transitions, instruments and sound effects are rendered locally.

## Rebuild

System requirements include Python 3.11+, Chromium on PATH, FFmpeg with libx264 and AAC, and ffprobe. The browser uses offline mode.

    python -m pip install numpy scipy playwright
    python make.py proof
    python make.py cover master original
    sh finish.sh

The first command after installation renders a silent 360 × 640 proof. The second produces the cover and both full-size silent renders. To render just the longer picture, omit original. If you already have the previous film, you can skip original and run the following to replace only its audio in a separate export.

    SHORT_FILM=/path/to/QFold-Off-at-Six.mp4 sh finish.sh

## Editing

- art.js contains the opening, initial composer, sunset clock, living room and brand lockup. The render function maps the first 18 seconds to the original animation.
- story.js controls the longer cut. The seq list in story sets the entry points for review, planner, agent, evening, comments, Reel, TikTok handoff and closing mark. All times are seconds from the start. Update absolute motion cues and their corresponding sound cues together.
- short-art.js contains the original 27-second picture. The delivered short remix copied the exact original video stream.
- stills/0.png is the post image. stills/1.png is a four-frame sheet with the coffee pour, overhead, creator recording and evening. stills/2.png is the next morning. assets contains the two embedded fonts and licenses.
- music.py generates a deterministic 100 BPM stereo score at 48 kHz. Edit prog and mel for harmony and guitar, the beat loop for drums, and the lower cue sheet for shutter, pour, keys, taps, dial and notifications. Run python music.py for track.wav or python music.py short for short.wav. No music samples or external services are required.
- make.py sets duration, frame rate, outputs and proof sizes. finish.sh muxes H.264 and AAC with a front-loaded index.

## Review notes

Draft confirmation is separate from time selection. Agent scheduling assumes a connected external MCP client with scheduling permission and a saved media draft. The inbox requires comment access. Publishing and reply results are simulated and the interface is simplified for the film. TikTok is a manual transfer. The film shows caption copying and MP4 download, with the actual post left to the creator. No platform or account was contacted by this demo.

The final 60-second master and Android file both decoded through 1,800 frames at 30 fps. Both measure −14.1 LUFS integrated with a true peak of −1.8 dBTP. The short version measures −13.9 LUFS and −1.8 dBTP. The phone version uses 720 × 1280 H.264 constrained baseline and the same stereo AAC as the master. Verification used software decoding and phone-size frame inspection.
