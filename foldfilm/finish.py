"""Create the cutdown and small viewing copies, then verify audio, video and duration."""

import json, re, subprocess as sp, sys
from pathlib import Path
import numpy as np
from scipy.io import wavfile


def run(args):
    sp.run(["ffmpeg", "-loglevel", "error", "-xerror", "-y"] + args, check=True)


def encode(inargs, stem, small=False):
    video = (
        ["-crf", "16"]
        if not small
        else [
            "-vf",
            "scale=-2:720" if "Wide" in stem else "scale=720:-2",
            "-b:v",
            "2440k",
            "-maxrate",
            "2770k",
            "-bufsize",
            "3150k",
        ]
    )
    run(
        inargs
        + [
            "-c:v",
            "libx264",
            "-threads",
            "2",
            "-preset",
            "veryfast",
            *video,
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "copy" if small else "aac",
            "-b:a",
            "192k",
            "-movflags",
            "+faststart",
            stem + ".mp4",
        ]
    )


def cut():
    R, score = wavfile.read("score.wav")
    s = score.astype(float)
    result = np.concatenate([s[0 : R * 10], s[R * 15 : R * 17], s[R * 21 :]])
    for at, src in [(10, 15), (12, 21)]:
        n = int(0.1 * R)
        k = np.linspace(0, 1, n)[:, None]
        result[R * at - n : R * at] = (
            result[R * at - n : R * at] * (1 - k) + s[R * src - n : R * src] * k
        )
    wavfile.write("short.wav", R, result.astype("int16"))
    # Pass the chosen frames through a raw YUV stream to reset timestamps at the cuts.
    dec = sp.Popen(
        [
            "ffmpeg",
            "-v",
            "error",
            "-threads",
            "2",
            "-i",
            "QFold-Vertical.mp4",
            "-vf",
            "select='lt(n,300)+between(n,450,509)+between(n,624,713)'",
            "-fps_mode",
            "passthrough",
            "-pix_fmt",
            "yuv420p",
            "-f",
            "rawvideo",
            "-",
        ],
        stdout=sp.PIPE,
    )
    sp.run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-f",
            "rawvideo",
            "-framerate",
            "30",
            "-s",
            "1080x1920",
            "-pix_fmt",
            "yuv420p",
            "-i",
            "-",
            "-i",
            "short.wav",
            "-c:v",
            "libx264",
            "-threads",
            "2",
            "-color_primaries",
            "bt709",
            "-color_trc",
            "bt709",
            "-colorspace",
            "bt709",
            "-crf",
            "16",
            "-preset",
            "veryfast",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-movflags",
            "+faststart",
            "QFold-15s.mp4",
        ],
        stdin=dec.stdout,
        check=True,
    )
    assert dec.wait() == 0


def check(name):
    path = Path(name + ".mp4")
    d = json.loads(
        sp.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-of",
                "json",
                "-show_streams",
                "-show_format",
                str(path),
            ]
        )
    )
    v, a = d["streams"]
    w, h = (1920, 1080) if "Wide" in name else (1080, 1920)
    if "Review" in name:
        w = w * 2 // 3
        h = h * 2 // 3
        assert path.stat().st_size < 10485760
    fps = v["avg_frame_rate"]
    length = 15 if "-15s" in name else 24
    assert (v["width"], v["height"], v["codec_name"], fps, int(v["nb_frames"])) == (
        w,
        h,
        "h264",
        "30/1",
        length * 30,
    )
    assert a["codec_name"] == "aac" and a["channels"] == 2
    assert (
        abs(float(d["format"]["duration"]) - length) < 0.02
        and abs(float(a["duration"]) - length) < 0.05
    )
    scan = sp.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-xerror",
            "-threads",
            "2",
            "-i",
            str(path),
            "-vf",
            "blackdetect=d=0.2:pix_th=0.05",
            "-af",
            "ebur128=peak=true",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
        check=True,
    ).stderr
    assert "black_start:" not in scan
    peak = float(re.findall(r"Peak:\s+([-0-9.]+) dBFS", scan)[-1])
    assert -8 < peak < -0.2
    loud = float(re.findall(r"I:\s+([-0-9.]+) LUFS", scan)[-1])
    print(
        f"{path}   {w}×{h}  {length}s  {length*30} frames  {path.stat().st_size/1e6:.2f} MB  {loud} LUFS  {peak} dBTP",
        flush=True,
    )


if __name__ == "__main__":
    sources = sys.argv[1:] or ["Vertical", "15s", "Widescreen"]
    for src in sources:
        if src == "15s":
            cut()
        name = "QFold-" + src
        check(name)
        encode(["-i", name + ".mp4"], name + "-Review", True)
        check(name + "-Review")
