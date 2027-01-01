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