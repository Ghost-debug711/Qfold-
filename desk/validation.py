from core import *
from fractions import Fraction
import json, subprocess


def inspect(asset):
    path = root / asset
    try:
        result = subprocess.run(
            [
                "ffprobe",
                "-v",
                "error",
                "-protocol_whitelist",
                "file",
                "-format_whitelist",
                "mov,jpeg_pipe,png_pipe,image2",
                "-show_streams",
                "-show_format",
                "-of",
                "json",
                str(path),
            ],
            capture_output=True,
            timeout=15,
            check=True,
        )
        d = json.loads(result.stdout)
        (v,) = [s for s in d["streams"] if s["codec_type"] == "video"]
        w, h = v["width"], v["height"]
        ratio = w / h
        if media(asset) == "VIDEO":
            if (
                "mov" not in d["format"]["format_name"]
                or v["codec_name"] != "h264"
                or v["pix_fmt"] != "yuv420p"
                or v.get("field_order") not in ("progressive", "unknown", None)
                or not 23 <= Fraction(v["avg_frame_rate"]) <= 60
                or w > 1920
                or not 0.1 <= ratio <= 10
                or int(v["bit_rate"]) > 25000000
            ):
                raise ValueError
            for a in d["streams"]:
                if a["codec_type"] == "audio" and (
                    a["codec_name"] != "aac"
                    or int(a["sample_rate"]) > 48000
                    or a["channels"] > 2
                ):
                    raise ValueError
            duration = float(d["format"]["duration"])
            if not 0 < duration <= 900:
                raise ValueError
        else:
            duration = 0
            if (
                path.stat().st_size > 8000000
                or v["codec_name"] != ("png" if asset.endswith(".png") else "mjpeg")
                or not 0.1 <= ratio <= 10
                or max(w, h) > 4096
            ):
                raise ValueError
        return ratio, duration, w
    except Exception:
        raise ValueError(
            "Use JPEG/PNG ≤8 MB or H.264 MP4 ≤300 MB, 23–60 fps, AAC, width ≤1920."
        ) from None


def validate(caps, asset):
    if not caps:
        raise ValueError("Choose a destination.")
    kind = media(asset)
    if asset:
        ratio, duration, w = inspect(asset)
    for p, text in caps.items():
        if p == "ig":
            if len(text) > 2200 or text.count("#") > 30 or text.count("@") > 20:
                raise ValueError(
                    "Instagram allows 2,200 characters, 30 hashtags and 20 mentions."
                )
            if (
                kind == "TEXT"
                or kind == "IMAGE"
                and (
                    not asset.endswith(".jpg")
                    or not 0.8 <= ratio <= 1.91
                    or not 320 <= w <= 1440
                )
                or kind == "VIDEO"
                and duration < 3
            ):
                raise ValueError(
                    "Instagram needs JPEG 4:5–1.91:1, width 320–1440, or a 3–900 second Reel."
                )
        if p == "threads" and (
            len(text.encode()) > 500
            or len(re.findall(r"https?://", text, re.I)) > 5
            or kind == "TEXT"
            and not text.strip()
            or kind == "VIDEO"
            and duration > 300
        ):
            raise ValueError(
                "Threads needs text or media. Limit 500 UTF-8 bytes, five links and five minutes."
            )
        if p == "x" and (
            not text.strip()
            or sum(
                (
                    max(23, len(x.encode()))
                    if x.startswith(("http://", "https://"))
                    else len(x.encode())
                )
                for x in re.split(r"(https?://\S+)", text)
            )
            > 280
        ):
            raise ValueError("X is text only, up to 280 weighted bytes.")
        if p == "tt" and (kind != "VIDEO" or len(text) > 2200):
            raise ValueError("TikTok handoff needs MP4 and at most 2,200 characters.")


def prepare(asset):
    """Make an ingestion copy with a front-loaded index and no MP4 edit list."""
    inspect(asset)
    if media(asset) != "VIDEO":
        return
    path = root / asset
    temp = path.with_suffix(".tmp.mp4")
    try:
        subprocess.run(
            [
                "ffmpeg",
                "-nostdin",
                "-loglevel",
                "error",
                "-protocol_whitelist",
                "file",
                "-format_whitelist",
                "mov",
                "-i",
                str(path),
                "-map",
                "0:v:0",
                "-map",
                "0:a:0?",
                "-map_metadata",
                "-1",
                "-c:v",
                "copy",
                "-c:a",
                "aac",
                "-b:a",
                "128k",
                "-use_editlist",
                "0",
                "-movflags",
                "+faststart",
                str(temp),
            ],
            check=True,
            timeout=150,
            capture_output=True,
        )
        if temp.stat().st_size > 300000000:
            raise ValueError
        temp.replace(path)
        inspect(asset)
    except Exception:
        raise ValueError(
            "Could not prepare the MP4. Try exporting H.264 with AAC under 300 MB."
        ) from None
    finally:
        temp.unlink(missing_ok=True)
