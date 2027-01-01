"""Compare both exposure models for an LED that changes speed on a circle."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from bulbot.exposure import accumulate_light, long_exposure
from bulbot.light import render_glow

OUTPUT_DIR = Path(__file__).resolve().parents[1] / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

frames = []
# Frames are equally spaced in time; the sine term makes the LED
# fastest at the right of the circle and slowest at the left.
for time in np.linspace(0, 2 * np.pi, 360, endpoint=False):
    angle = time + 0.6 * np.sin(time)
    center = (100 + 60 * np.sin(angle), 100 + 60 * np.cos(angle))
    frames.append(render_glow((200, 200), center, sigma=2))

brightest = long_exposure(frames)
accumulated = accumulate_light(frames, gain=1 / 13)
side_by_side = np.hstack([brightest, accumulated])
plt.imsave(OUTPUT_DIR / "speed.png", side_by_side, cmap="inferno", vmin=0, vmax=255)

print("left (slow):", accumulated[100, 40])
print("right (fast):", accumulated[100, 160])
