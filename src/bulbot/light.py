import numpy as np

def render_dot(shape, center, radius):
    image = np.zeros(shape, dtype=np.uint8)
    rows, cols = shape
    center_row, center_col = center
    for row in range(rows):
        for col in range(cols):
            dr = row - center_row
            dc = col - center_col
            if dr**2 + dc**2 <= radius**2:
                image[row, col] = 255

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
