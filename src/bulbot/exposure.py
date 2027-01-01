import numpy as np

def brighter(a, b):
    rows, cols = a.shape
    result = np.zeros((rows, cols), dtype=a.dtype)
    for row in range(rows):
        for col in range(cols):
            if a[row, col] > b[row, col]:
                result[row, col] = a[row, col]
            else:
                result[row, col] = b[row, col]

    return result

def long_exposure(frames):
    result = np.zeros(frames[0].shape)
    for frame in frames:
        result = brighter(result, frame)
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
