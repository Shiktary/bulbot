import numpy as np
from bulbot.exposure import long_exposure

def test_keeps_brightest_pixel():
    a = np.array([[0, 255], [0, 0]])
    b = np.array([[0, 0], [100, 0]])
    expected = np.array([[0, 255], [100, 0]])
    assert np.array_equal(long_exposure([a, b]), expected)