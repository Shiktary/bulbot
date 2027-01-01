import numpy as np

def render_dot(shape, center, radius):
    """Draw a sharp disk of brightness 255 around `center` (row, col)."""
    rows, cols = np.ogrid[:shape[0], :shape[1]]
    center_row, center_col = center
    distance_squared = (rows - center_row) ** 2 + (cols - center_col) ** 2

    image = np.zeros(shape, dtype=np.uint8)
    image[distance_squared <= radius**2] = 255
    return image


def render_glow(shape, center, sigma):
    """Draw a soft light spot with a Gaussian falloff, as a float image.

    The peak is 255 at `center` (row, col); `sigma` is the glow width in pixels.
    """
    if sigma <= 0:
        raise ValueError("sigma must be positive")

    rows, cols = np.ogrid[:shape[0], :shape[1]]
    center_row, center_col = center
    distance_squared = (rows - center_row) ** 2 + (cols - center_col) ** 2
    return 255 * np.exp(-distance_squared / (2 * sigma**2))
