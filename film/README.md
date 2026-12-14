# SG LABZ · The Work Behind the Frame

Run from this directory on Linux with Python 3 (NumPy, SciPy, Pillow), g++ with C++17, FFmpeg with libx264, and URW Base35 Nimbus Sans Regular and Bold OTF installed. Adjust font paths in build.py for other systems.

    python build.py preview
    bash finish.sh

Preview writes a 270×480 motion test. finish.sh renders the 1080 master, 720 review and cover, then samples the master into /tmp/check.jpg. Outputs are overwritten. No network or supplied media required.

- design.h holds the palette and key times in seconds. Keep decimal literals and the variable names so the audio parser can read the cues. Frames 22, 336 and 456 are the three contacts, counting from zero.
- scene.cpp projects the slab, light sheet and framing guides. Edit the ease intervals near the start of main for individual moves and holds. If moving a whole section, shift its numeric endpoints too.
- build.py sets the wordmark, tagline, optional logo path, type placement, seeded sound synthesis, resolution and encoder options. Logo uses the alpha silhouette at its original aspect ratio. Adjust font size for longer copy.
- The design is fixed at 600 frames, 30 fps. Keep width at 1080 or below, divisible by 18 for even 9:16 output. finish.sh controls the review encode and cover time.
