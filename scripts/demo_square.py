"""Draw a closed square with an LED moving at constant speed."""

from pathlib import Path

import matplotlib.pyplot as plt

from bulbot.exposure import accumulate_light
from bulbot.light import render_glow
from bulbot.path import trace_corners

OUTPUT_DIR = Path(__file__).resolve().parents[1] / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

corners = [(40, 40), (40, 160), (160, 160), (160, 40), (40, 40)]

# The path ends where it began; drop the last point so that the
# starting corner is not exposed twice.
points = trace_corners(corners, spacing=1)[:-1]

frames = (render_glow((200, 200), point, sigma=2) for point in points)
image = accumulate_light(frames, gain=0.18)
plt.imsave(OUTPUT_DIR / "square.png", image, cmap="inferno", vmin=0, vmax=255)

print("frames:", len(points))
print("edge middles:", image[40, 100], image[100, 160], image[160, 100], image[100, 40])
print("corners:", image[40, 40], image[40, 160], image[160, 160], image[160, 40])
print("brightest pixel:", image.max())
