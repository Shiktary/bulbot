import numpy as np

def brighter(a, b):
    """Return the brighter value of two same-sized images at every pixel."""
    if a.shape != b.shape:
        raise ValueError("images must have the same shape")
    return np.maximum(a, b)


def long_exposure(frames):
    """Return the brightest value each pixel reaches over all frames."""
    result = None
    for frame in frames:
        if result is None:
            result = frame.copy()
        else:
            result = brighter(result, frame)

    if result is None:
        raise ValueError("at least one frame is required")

    return result


def accumulate_light(frames, gain):
    """Sum light over time like a camera sensor and return a uint8 image.

    `gain` scales the sum (camera sensitivity); values above 255 saturate.
    """
    total = None
    for frame in frames:
        if total is None:
            total = np.zeros(frame.shape, dtype=np.float64)
        if frame.shape != total.shape:
            raise ValueError("all frames must have the same shape")
        total += frame

    if total is None:
        raise ValueError("at least one frame is required")

    return np.clip(np.rint(total * gain), 0, 255).astype(np.uint8)
