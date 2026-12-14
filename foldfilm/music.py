"""QFold · Night Shift, 120 bpm. No samples."""

import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io.wavfile import write

R = 48000
dur = 24
N = R * dur
rng = np.random.default_rng(413)
tau = np.pi * 2


def clock(d):
    return np.arange(int(d * R)) / R


def noise(t, lo, hi):
    a = sosfilt(
        butter(2, [lo, hi], fs=R, btype="bandpass", output="sos"),
        rng.normal(size=len(t)),
    )
    return a / (a.std() + 1e-9)


main = np.zeros((N, 2))
wet = main.copy()


def add(start, wave, amp=0.1, pan=0, send=0.17):
    a = round(start * R)
    d = min(N - a, len(wave))
    if d <= 0:
        return
    j = max(0, -a)
    x = wave[j:d] * amp
    for i, k in enumerate([-1, 1]):
        w = x * np.sqrt(0.5 + 0.5 * k * pan)
        main[a + j : a + d, i] += w
        wet[a + j : a + d, i] += w * send


def hz(n):
    return 440 * 2 ** ((n - 69) / 12)


def bell(start, n, amp=0.12, pan=0, life=1, bright=0.5):
    t = clock(3.3 * life)
    f = hz(n)
    phase = tau * f * t + 0.015 * np.sin(17 * t)
    v = np.sin(phase + bright * 1.2 * np.sin(phase * 2.004) * np.exp(-16 * t))
    v += 0.53 * np.sin(phase * 0.9987) * np.exp(-2 * t) + 0.24 * np.sin(
        phase * 2.0009
    ) * np.exp(-5 * t)
    v += bright * 0.15 * np.sin(phase * 4.012) * np.exp(-8 * t)
    add(start, v * np.exp(-3.85 * t / life) * (1 - np.exp(-660 * t)), amp, pan, 0.52)
    add(
        start + 0.373,
        v * np.exp(-6 * t / life) * (1 - np.exp(-500 * t)),
        amp * 0.22,
        -pan,
        0.39,
    )


def chord(start, notes, d=2):
    t = clock(d + 0.81)
    e = (1 - np.exp(-5.5 * t)) * np.exp(-0.35 * t) * np.exp(-np.maximum(t - d, 0) * 7)
    for i, n in enumerate(notes):
        for k in [-1, 1]:
            f = hz(n) * (1 + 0.0017 * k)
            p = tau * f * t + rng.random() * tau + 0.12 * np.sin(t * 4)
            v = np.sin(p) + 0.16 * np.sin(2 * p) + 0.064 * np.sin(3 * p)
            add(start, v * e, 0.035, k * (0.32 + i * 0.11), 0.52)


def bass(start, n, d, a=0.19):
    t = clock(d)
    p = tau * (hz(n) * t + 0.34 * (1 - np.exp(-t * 23)))
    add(
        start,
        np.tanh(1.24 * np.sin(p) + 0.28 * np.sin(2 * p) + 0.22 * np.sin(3 * p))
        * (1 - np.exp(-55 * t))
        * np.minimum((d - t) * 9, 1)
        * np.exp(-0.59 * t),
        a,
        0,
        0.02,
    )


def kick(start, amp=0.36):
    t = clock(0.56)
    p = tau * (48 * t + 2.1 * (1 - np.exp(-43 * t)) + 0.17 * (1 - np.exp(-460 * t)))
    add(
        start,
        (np.sin(p) * np.exp(-8 * t) + 0.045 * noise(t, 1200, 4500) * np.exp(-96 * t))
        * (1 - np.exp(-t * 1100)),
        amp,
        0,
        0.038,
    )


def click(start, pitch=1, amp=0.055, pan=0):
    t = clock(0.083)
    f = pitch * 740 * tau * t
    v = (
        np.sin(f)
        + 0.54 * np.sin(f * 2.35)
        + 0.21 * np.sin(f * 4.66)
        + noise(t, 1600, 6800) * 0.73
    ) * np.exp(-99 * t)
    add(start, v * (1 - np.exp(-t * 2900)), amp, pan, 0.21)


def air(start, d=0.7, level=0.06, side=1):
    t = clock(d)
    phase = t / d
    for i in [1, -1]:
        v = noise(t, 200, 1700) * (1 - phase) + noise(t, 1410, 7900) * phase * 0.53
        v += 0.58 * noise(t, 60, 440)
        add(
            start - d * 0.66 + i * 0.023,
            v * (np.sin(np.pi * phase) ** 2.8),
            level,
            side * i * 0.8,
            0.36,
        )


def hit(start):
    kick(start, 0.42)
    t = clock(1.55)
    add(
        start,
        np.sin(tau * (43 * t + 1.2 * (1 - np.exp(-t * 19)))) * np.exp(-3.3 * t),
        0.31,
        0,
        0.13,
    )
    add(start, noise(t, 350, 4800) * np.exp(-10 * t), 0.042, 0, 0.34)


for k in [-1, 1]:
    t = clock(24)
    add(
        0,
        (0.006 * noise(t, 150, 830) + 0.002 * noise(t, 600, 4300))
        * (0.75 + 0.23 * np.sin(3.6 * t + k)),
        1,
        0.92 * k,
    )
for start, f in [(0.45, 1880), (0.663, 2260), (18.87, 2290), (19.02, 2610)]:
    t = clock(0.17)
    add(
        start,
        np.sin(tau * f * (t + 0.08 * np.sin(22 * t) / 22 + 1.3 * (t - 0.085) ** 2))
        * np.sin(t * 3.14 / 0.17) ** 2,
        0.022,
        0.5,
        0.72,
    )
notes = [
    [50, 57, 61, 64, 69],
    [49, 56, 61, 64, 68],
    [42, 52, 57, 61, 68],
    [40, 52, 56, 59, 66],
    [50, 54, 57, 61, 64],
    [49, 52, 57, 61, 64],
    [47, 54, 57, 61, 66],
    [40, 52, 56, 59, 64],
    [50, 54, 57, 61, 64],
    [47, 54, 57, 61, 66],
    [52, 56, 59, 64, 68],
    [45, 52, 59, 61, 64],
]
roots = [38, 37, 30, 28, 38, 37, 35, 28, 38, 35, 28, 33]
for j, row in enumerate(notes):
    a = 2 * j if j < 11 else 21
    chord(a, row, 2 if j < 10 else (1 if j == 10 else 2.55))
    bass(a, roots[j], 1.87 if j < 10 else (0.91 if j == 10 else 2.6), 0.19)
    if j in [2, 3, 4, 5, 6, 7]:
        kick(a)
        kick(a + 0.76, 0.24)
        kick(a + 1.49, 0.25)
        bass(a + 0.76, roots[j] + 12, 0.29, 0.11)
        for k in range(8):
            t = clock(0.22)
            add(
                a + k * 0.25 + 0.017 * (k % 2),
                noise(t, 6600, 13100) * np.exp(-t * (29 if k % 4 == 3 else 78)),
                (0.013 if k % 2 == 0 else 0.028),
                (-1) ** k * 0.42,
                0.115,
            )
        for off in [0.5, 1.5]:
            t = clock(0.23)
            add(a + off, noise(t, 840, 5500) * np.exp(-t * 26), 0.039, 0.09, 0.35)
            click(a + off, 0.38, 0.084)
        for k, idx in enumerate([2, 1, 3, 2, 4, 3, 1, 3]):
            bell(
                a + k * 0.25,
                row[idx] + 12,
                0.041 * (1 if k % 2 == 0 else 0.56),
                np.sin(k * 3.42) * 0.73,
                0.42,
                0.61,
            )
for t, n, l in [
    (0, 76, 1.25),
    (0.72, 73, 0.9),
    (1.46, 69, 0.8),
    (2, 68, 1.47),
    (2.75, 73, 1),
    (3.48, 76, 0.87),
    (4, 81, 1.35),
    (5, 80, 0.55),
    (5.48, 76, 1.3),
    (6.84, 71, 0.71),
    (7.5, 68, 0.88),
    (8, 69, 1.3),
    (9.48, 73, 0.65),
    (10, 76, 0.9),
    (11.5, 80, 0.7),
    (12, 78, 1.17),
    (13, 73, 0.8),
    (14, 71, 1),
    (15, 76, 0.96),
    (15.25, 80, 1.1),
    (16, 81, 1.35),
    (17.02, 76, 1.82),
    (18, 73, 1.7),
    (19.46, 71, 1.08),
    (20, 68, 0.92),
    (20.74, 71, 0.7),
    (21, 69, 2),
    (21.04, 76, 1.9),
    (21.2, 81, 2),
]:
    bell(t, n, 0.104 if t < 4 or t >= 16 else 0.079, 0.24 * np.cos(t * 4), l)
for a in [0, 2, 5, 13, 15, 17, 21]:
    hit(a)
for i, a in enumerate([1.94, 4.5, 6.85, 7.99, 10.54, 13.48, 17, 20.78]):
    air(a, 0.68 if i in [2, 3, 4, 5] else 1.26, 0.056 if i != 3 else 0.022, (-1) ** i)
for t in [0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 11.5, 12, 12.5, 13, 15, 15.4]:
    click(t, 1 if t % 1 == 0 else 1.37, 0.102 if t > 10 else 0.075)
for a in [7.36, 8.37]:
    for i in range(13):
        click(
            a + i * 0.073 + rng.random() * 0.025,
            0.65 + rng.random() * 0.66,
            0.022 + rng.random() * 0.021,
            (i - 6) / 18,
        )
for k in range(2):
    t = clock(2.68)
    ir = noise(t, 180, 5200) * np.exp(-t * 3.5) * np.minimum(t * 25, 1)
    ir /= np.linalg.norm(ir)
    main[:, k] += fftconvolve(wet[:, k], ir)[:N] * 0.89
main = sosfilt(butter(2, 30, "highpass", fs=R, output="sos"), main, axis=0)
main = np.tanh(main * 1.82)
main *= 0.816 / np.max(abs(main))
main[-R:] *= np.linspace(1, 0, R)[:, None] ** 1.35
write("score.wav", R, (main * 32767).astype(np.int16))
