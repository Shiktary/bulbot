import numpy as np
from bulbot.light import render_dot

def test_dot_is_centered_and_round():
    image = render_dot((5, 5), (2, 2), 1)
    assert image[2, 2] == 255             # merkez
    assert image[0, 0] == 0               # köşe karanlık
    assert np.count_nonzero(image) == 5   # artı şekli