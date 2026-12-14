# QFold After Hours

**Clock out at six. Post at eight.** A sunset over a lake turns into the image in a QFold draft. The same lake is waiting at the end.

## Choose a file

- Use QFold-Vertical.mp4 for the 24-second story in 9:16.
- Use QFold-15s.mp4 for the 15-second social spot. It jumps from the two caption drafts to the scheduling confirmation.
- Use QFold-Widescreen.mp4 for a 24-second 16:9 homepage or presentation placement.
- The Review versions are 720p copies for a phone. The masters are 1080p H.264 with 48 kHz stereo AAC at 30 fps.
- QFold-Cover and QFold-Banner are separate portrait and landscape poster compositions.

The ad shows a simulated workflow. The phone, time wheel, and floating cards are motion graphics. The composer, fields and planner are captures of QFold in dry mode. An original animated landscape replaces the media placeholder. This is an introduction to the product, with no live account activity or client metrics.

## Rebuild

Run these commands in this directory. The bundled captures are enough. No QFold login, API keys, server or online renderer are required.

Use Python 3.12, FFmpeg with ffprobe and libx264, Chromium on PATH under the name chromium, and a Linux shell. This project used Chromium 156 and Playwright 1.62.0.

```sh
python -m pip install numpy scipy playwright
python music.py
python render.py QFold-Vertical
python render.py QFold-Widescreen --wide
python render.py QFold-Cover --cover
python render.py QFold-Banner --wide --cover
python finish.py
```

To preview quickly use `python render.py draft --test` after generating the music. Add `--wide` for landscape. The preview is one third of the master dimensions at 15 fps.

## Edit

- Headline copy and cue times live in cut.js. The master runs 24 seconds. The time wheel lands at 12 seconds, the save tap is at 13 and the scheduling tap at 15. The final brand chord lands at 21 seconds.
- design.js has the wordmark, palette, type, easing and other drawing tools. mountains.js controls the seeded mountain ranges, sky, water, stars and trees.
- music.py creates the original score, sound effects and mix from oscillators, noise and envelopes. There are no external sound samples. finish.py edits the alternate cut, makes the viewing copies and checks playback, dimensions, timing and loudness.
- assets contains UI images from the local app and fonts with their respective license notices. capture.py is optional and only needed to refresh UI plates. Run from a sibling folder of desk with QFold dependencies, Pillow, Playwright and Chromium installed. It starts a loopback dry-run instance on port 18785 with a temporary account. A fresh capture will use the current calendar. To change captions, capture new UI plates and check text reveal widths in fillcard.
- Make sure the planner and field captures still line up after a UI change. The supplied plates were recorded at a 390 by 844 CSS pixel viewport at 3× density. Never substitute screenshots containing real tokens or private conversations.
