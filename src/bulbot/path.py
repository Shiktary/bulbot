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


def join_strokes(strokes, spacing):
    """Join strokes into one arm path of ((row, col), led_on) steps.

    The LED is on along each stroke and off while moving to the next one.
    Moves are sampled at most `spacing` apart, like the strokes themselves.
    """
    if spacing <= 0:
        raise ValueError("spacing must be positive")

    steps = []
    for stroke in strokes:
        if not stroke:
            continue
        if steps:
            last_point, _ = steps[-1]
            distance = math.dist(last_point, stroke[0])
            if distance == 0:
                # Already lit by the previous stroke.
                stroke = stroke[1:]
            else:
                gaps = math.ceil(distance / spacing)
                move = interpolate(last_point, stroke[0], gaps + 1)
                # Both ends belong to strokes, so only the middle is dark.
                steps.extend((point, False) for point in move[1:-1])
        steps.extend((point, True) for point in stroke)

    return steps
