import numpy as np
import pytest

from bulbot.exposure import accumulate_light, brighter, long_exposure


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


def test_brighter_rejects_different_shapes():
    with pytest.raises(ValueError):
        brighter(np.zeros((2, 2)), np.ones((3, 3)))
    with pytest.raises(ValueError):
        brighter(np.zeros((2, 2)), np.ones((1, 1)))


def test_brighter_does_not_depend_on_argument_order():
    dark = np.array([[0]], dtype=np.uint8)
    dim = np.array([[0.7]])
    assert brighter(dark, dim)[0, 0] == 0.7
    assert brighter(dim, dark)[0, 0] == 0.7


def test_long_exposure_rejects_no_frames():
    with pytest.raises(ValueError):
        long_exposure([])


def test_long_exposure_accepts_generator():
    values = [10, 30, 20]
    frames = (np.array([[value]]) for value in values)
    assert long_exposure(frames)[0, 0] == 30


@pytest.mark.parametrize("dtype", [np.uint8, np.float64])
def test_long_exposure_keeps_dtype(dtype):
    frame = np.zeros((2, 2), dtype=dtype)
    assert long_exposure([frame, frame]).dtype == dtype


def test_long_exposure_returns_a_copy():
    frame = np.zeros((2, 2), dtype=np.uint8)
    result = long_exposure([frame])
    result[0, 0] = 255
    assert frame[0, 0] == 0
