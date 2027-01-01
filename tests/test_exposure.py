import numpy as np
import pytest

from bulbot.exposure import accumulate_light, long_exposure


def test_keeps_brightest_pixel():
    a = np.array([[0, 255], [0, 0]])
    b = np.array([[0, 0], [100, 0]])
    expected = np.array([[0, 255], [100, 0]])
    assert np.array_equal(long_exposure([a, b]), expected)


def test_longer_light_is_brighter():
    both = np.array([[200, 200]], dtype=np.uint8)
    left = np.array([[200, 0]], dtype=np.uint8)
    # Left pixel is lit for 3 frames, right pixel for 1.
    result = accumulate_light([both, left, left], gain=0.25)
    assert np.array_equal(result, [[150, 50]])


def test_accumulated_light_saturates():
    frame = np.array([[255]], dtype=np.uint8)
    result = accumulate_light([frame] * 10, gain=0.5)
    assert result.dtype == np.uint8
    assert result[0, 0] == 255


def test_accumulate_rejects_no_frames():
    with pytest.raises(ValueError):
        accumulate_light([], gain=1.0)


def test_accumulate_rejects_different_shapes():
    with pytest.raises(ValueError):
        accumulate_light([np.zeros((2, 2)), np.ones((1, 1))], gain=1.0)
