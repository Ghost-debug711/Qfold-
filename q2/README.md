# QFold • One Drop

18 seconds, portrait, 30 fps. The film imagines a creator announcing a new series of sculptural prints on Instagram and starting a conversation on Threads. The two destinations share one asset and one scheduled time in Lagos. The interface is stylized for the ad. The film and demo work offline and contain no connected account or actual scheduling.

## Try the ad

Open QFold-Try.html in a modern browser. Tap an artwork or drag one to the drop zone. Tap a caption to swap its wording. Choose Set time and move the sun or moon around the arc, then tap Schedule both. The demo supports 4 to 8 PM WAT in 15-minute steps. The last screen resets on tap. Keyboard controls include arrows to choose art or time, 1 and 2 for captions, and Enter to advance.

## Build

On Linux use system Chromium on PATH, FFmpeg with libx264 and AAC, Python 3.11+ and g++ with GNU libstdc++. Install Python dependencies with

    python -m pip install pillow playwright numpy scipy

Then from this directory run

    python bake.py full
    python make.py app proof
    python test.py
    python make.py master cover
    sh finish.sh

bake.py compiles form.cpp and rasterizes the three parametric sculptures and opening turntable sequence to stills/. The seed-free mesh uses analytic normals, shadow samples and a CPU depth buffer. For just the demo use python bake.py then python make.py app. Both Manrope and DM Sans are embedded locally under their included licenses.

art.js contains the palette, typography, captions, time, motion curves, cursor and logo. render(t) dispatches the scenes in seconds. intro runs to 3 s, split to 7 s, face to 11.5 s, result to 15 s and end to 18 s, including overlaps. Adjust play.html for interactions, demo copy, touch events and keyboard controls. score.py sets cue times for the 120 BPM synthesized music, taps, typing, sweeps and clock ticks. make.py sets dimensions, duration and frame rate. finish.sh encodes and probes both outputs. Intermediate proof.mp4 and master.mp4 are silent.

## References reviewed

- [Apple AirPods Pro product film](https://www.apple.com/airpods-pro/) — the opening sequence moves from a swirling ring to the product itself. Our first shot pulls back from a rotating ribbed sculpture to reveal a selectable image.
- [Ordinary Folk, Webflow](https://www.ordinaryfolk.co/project/webflow-a-new-era-of-no-code) — the sample follows graphic shapes through changes of scale. In QFold the artwork connects the gallery, captions and queue.
- [BUCK, Google Vids](https://buck.co/work/google-vids) — the feature demo gives the pointer a clear role. Our cursor compresses when it clicks, and the click drives the transition.
- [BUCK, Notion AI](https://buck.co/work/notion-ai) — small responses give a utility a personality. Here the movable sun sets the time and changes the landscape.

No footage or audio from these references appears in the film.

## Checks

The 360 × 640 motion proof led to a safer headline position, a smoother handoff between the image and the post cards, and a higher-contrast time zone label. A short attack fade fixed an AAC peak in the opening beat. Both finished files decoded through frame 540. Their integrated loudness is −15.8 LUFS. The 1080p master reached −2.0 dBTP and the 720p Android version reached −1.9 dBTP. Both carry stereo AAC and a front-loaded MP4 index. The touch test uses offline Chromium with a 390 × 844 mobile viewport. Device playback depends on the phone and the app opening the file.
