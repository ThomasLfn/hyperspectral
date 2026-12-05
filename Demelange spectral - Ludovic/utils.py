import numpy as np
import matplotlib.pyplot as plt


def show_rgb(hsi, r=33, g=21, b=11):
    rgb = hsi[:, :, [r, g, b]].astype(float)
    rgb_min = np.min(rgb)
    rgb_max = np.max(rgb)
    rgb_normalized = (rgb - rgb_min) / (rgb_max - rgb_min)

    plt.imshow(rgb_normalized)
    plt.show()