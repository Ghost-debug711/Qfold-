# QFold • Off at Six

A 27-second vertical product ad. One creator shoots an iced latte at home, writes a recipe for Instagram and a Lagos price question for Threads, and schedules both for 8 PM WAT. The evening scene demonstrates the benefit while she is offline.

The fictional creator is portrayed with original AI-generated photographs. She is not a customer giving a testimonial. The posts, scheduling interface and delivery confirmations are illustrative. No platform calls or real posts are involved. Use this cut for concept review until live publishing is verified.

## Rebuild

On Linux with Chromium and FFmpeg (libx264 and AAC) on PATH, run

    python -m pip install playwright scipy numpy
    python make.py app proof
    python test.py
    python make.py cover master
    sh finish.sh

proof.mp4 and master.mp4 are silent intermediate renders. The deliverables are QFold-Off-at-Six.mp4, QFold-Off-at-Six-Android.mp4, QFold-Off-at-Six.png and QFold-Try.html.

## Edit

- art.js contains the colors, brand lockup, cursor and camera. In render(t), t is film time in seconds. workflow(t) runs the underlying product sequence. opening and evening are the creator scenes. Edit both platform captions and the demo alternatives in card. Set hour to change the default dial and receipt time. Keep the 8 PM story copy in opening and evening in sync.
- stills/0.png is the square post. stills/1.png holds four equal squares ordered as pour, overhead, behind the scenes and off duty. The draw calls in picture select these at render time. No remote assets are loaded.
- score.py contains original synthesized audio and time-coded cues. Update audio cues when retiming the film. make.py sets dimensions, duration and frame rate. finish.sh creates two fast-start H.264 files with stereo AAC. Manrope and DM Sans licenses are in assets.
- play.html holds touch and keyboard controls. Open the generated QFold-Try.html in a modern browser. Tap or drag a photo, tap each caption to change its wording, set a time on the dial and tap Schedule both to see a simulated receipt. The demo does not contact social accounts. Arrow keys, 1, 2 and Enter are available.

## Checks

Reviewed a 360 by 640 motion proof, adjusted the opening framing, made the off-duty line explicit and held the final lockup longer. The mobile interaction test ran offline at 390 by 844. Both outputs decoded through 810 frames at 30 fps. Integrated audio is −16.2 LUFS and true peak is −2.3 dBTP. Android here describes an H.264 constrained baseline encode. Device playback was not physically tested.
