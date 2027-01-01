import numpy as np
import pytest

from bulbot.light import render_dot, render_glow


def test_dot_is_centered_and_round():
    image = render_dot((5, 5), (2, 2), 1)
    assert image[2, 2] == 255             # center
    assert image[0, 0] == 0               # dark corner
    assert np.count_nonzero(image) == 5   # plus shape


def test_glow_fades_with_distance():
    image = render_glow((11, 11), (5, 5), sigma=2)
    assert image[5, 5] == 255
    assert np.all(np.diff(image[5, 5:]) < 0)
    # One sigma away, a Gaussian falls to exp(-1/2) of its peak.
    assert image[5, 7] == pytest.approx(255 * np.exp(-0.5))


def test_glow_center_is_row_then_col():
    image = render_glow((5, 9), (1, 6), sigma=1)
    assert np.unravel_index(image.argmax(), image.shape) == (1, 6)


def test_glow_center_can_be_between_pixels():
    image = render_glow((1, 4), (0, 1.5), sigma=1)
    assert image[0, 1] == pytest.approx(image[0, 2])


@pytest.mark.parametrize("sigma", [0, -1])
def test_glow_rejects_non_positive_sigma(sigma):
    with pytest.raises(ValueError):
        render_glow((5, 5), (2, 2), sigma=sigma)
