import sys, base64, subprocess, shutil, os, time, argparse
from pathlib import Path
from playwright.sync_api import sync_playwright

os.chdir(Path(__file__).resolve().parent)
p = argparse.ArgumentParser()
p.add_argument("name")
p.add_argument("--wide", action="store_true")
p.add_argument("--test", action="store_true")
p.add_argument("--sheet", action="store_true")
p.add_argument("--cover", action="store_true")
a = p.parse_args()
assets = Path("assets")


def embed(path):
    return (
        "data:application/octet-stream;base64,"
        + base64.b64encode(path.read_bytes()).decode()
    )


def font(family, file, wt):
    return (
        "@font-face{font-family:"
        + family
        + ";font-weight:"
        + wt
        + ";src:url("
        + embed(assets / file)
        + ")}"
    )


css = (
    font("M", "manrope.woff2", "200 800")
    + font("D", "dm-sans.woff2", "100 1000")
    + font("I", "NimbusRoman-Italic.otf", "400")
)
imgs = "".join(
    f'<img id="{x.stem}" src="{embed(x).replace("application/octet-stream","image/png")}">'
    for x in assets.glob("*.png")
)
w, h = (1920, 1080) if a.wide else (1080, 1920)
div = 3 if a.test else 1
fps = 15 if a.test else 30
with sync_playwright() as pl:
    b = pl.chromium.launch(
        executable_path=shutil.which("chromium"),
        args=[
            "--disable-gpu",
            "--disable-dev-shm-usage",
            "--disable-background-timer-throttling",
        ],
    )
    page = b.new_page(offline=True)
    page.on("pageerror", lambda e: print(e, flush=True))
    page.set_content(f'<style>{css}</style>{imgs}<canvas id="out"></canvas>')
    page.evaluate(
        """async()=>{await Promise.all([...document.images].map(im=>im.decode()));for(let f of ['700 40px M','500 40px D','40px I'])await document.fonts.load(f);await document.fonts.ready}"""
    )
    page.add_script_tag(
        content=f"const W={w},H={h},div={div};\n"
        + Path("design.js").read_text()
        + Path("mountains.js").read_text()
        + Path("cut.js").read_text()
    )
    page.evaluate("setup()")

    def frame(t, png=False):
        return base64.b64decode(
            page.evaluate(
                '([t,png])=>{if(png)cover();else render(t);return out.toDataURL(png?"image/png":"image/jpeg",.984).split(",")[1]}',
                [t, png],
            )
        )

    if a.sheet:
        d = Path("/tmp/" + a.name)
        d.mkdir(exist_ok=True)
        for i, t in enumerate(
            [
                0.45,
                1.72,
                2.63,
                3.75,
                4.61,
                5.9,
                6.76,
                7.62,
                8.75,
                10.1,
                11.45,
                12.55,
                13.77,
                14.48,
                15.26,
                16.83,
                17.64,
                18.65,
                20.2,
                21.5,
                22.7,
                23.93,
            ]
        ):
            (d / f"{i:02d}.jpg").write_bytes(frame(t))
    elif a.cover:
        Path(a.name + ".png").write_bytes(frame(5.85, True))
    else:
        args = [
            "ffmpeg",
            "-hide_banner",
            "-loglevel",
            "error",
            "-y",
            "-f",
            "image2pipe",
            "-framerate",
            str(fps),
            "-vcodec",
            "mjpeg",
            "-i",
            "-",
            "-i",
            "score.wav",
            "-vf",
            "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p",
            "-c:v",
            "libx264",
            "-threads",
            "2",
            "-preset",
            "veryfast",
            "-crf",
            "17",
            "-color_primaries",
            "bt709",
            "-color_trc",
            "bt709",
            "-colorspace",
            "bt709",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-movflags",
            "+faststart",
            a.name + ".mp4",
        ]
        pipe = subprocess.Popen(args, stdin=subprocess.PIPE)
        start = time.time()
        for i in range(24 * fps):
            pipe.stdin.write(frame(i / fps))
            if i % (3 * fps) == 0:
                print(a.name, i, round(time.time() - start, 2), flush=True)
        pipe.stdin.close()
        assert pipe.wait() == 0
    b.close()
