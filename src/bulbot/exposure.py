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