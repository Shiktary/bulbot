import math


def interpolate(start, end, steps):
    """Return `steps` evenly spaced (row, col) points from start to end, inclusive."""
    if steps < 2:
        raise ValueError("steps must be at least 2 to include both ends")

    start_row, start_col = start
    end_row, end_col = end
    points = []
    for i in range(steps):
        t = i / (steps - 1)
        row = (1 - t) * start_row + t * end_row
        col = (1 - t) * start_col + t * end_col
        points.append((row, col))

    return points


def trace_corners(corners, spacing):
    """Return (row, col) points along the lines joining `corners` in order.

    Neighbouring points are at most `spacing` apart. Each edge is divided
    evenly so that every corner is hit exactly. Repeat the first corner at the
    end to close the shape.
    """
    if len(corners) < 2:
        raise ValueError("at least two corners are required")
    if spacing <= 0:
        raise ValueError("spacing must be positive")

    points = [corners[0]]
    for start, end in zip(corners, corners[1:]):
        length = math.dist(start, end)
        if length == 0:
            continue
        gaps = math.ceil(length / spacing)
        # Skip the first point: it is the end of the previous edge.
        points.extend(interpolate(start, end, gaps + 1)[1:])

    return points
