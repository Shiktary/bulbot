import matplotlib.pyplot as plt
import numpy as np
from bulbot.exposure import long_exposure
from bulbot.light import render_dot

frames = []
for angle in np.linspace(0, 2 * np.pi, 120):
    center = (100 + 60 * np.sin(angle), 100 + 60 * np.cos(angle))
    frames.append(render_dot((200, 200), center, 3))

plt.imsave("circle.png", long_exposure(frames), cmap="inferno")