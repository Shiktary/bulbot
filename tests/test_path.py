import math

import pytest

from bulbot.path import interpolate, trace_corners


def test_includes_both_ends_evenly_spaced():
    assert interpolate((0, 0), (10, 20), 3) == [(0, 0), (5, 10), (10, 20)]


def test_hits_float_ends_exactly():
    start, end = (0.1, 0.7), (0.3, -1.1)
    points = interpolate(start, end, 8)
    assert len(points) == 8
    assert points[0] == start
    assert points[-1] == end


@pytest.mark.parametrize("steps", [1, 0, -1])
def test_rejects_too_few_steps(steps):
    with pytest.raises(ValueError):
        interpolate((0, 0), (10, 20), steps)


def test_trace_writes_shared_corner_once():
    points = trace_corners([(0, 0), (0, 2), (2, 2)], spacing=1)
    assert points == [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2)]


def test_trace_uses_same_spacing_on_short_and_long_edges():
    points = trace_corners([(0, 0), (0, 10), (3, 10)], spacing=0.5)
    gaps = [math.dist(a, b) for a, b in zip(points, points[1:])]
    assert gaps == pytest.approx([0.5] * 26)


def test_trace_shrinks_spacing_to_hit_corners():
    points = trace_corners([(0, 0), (0, 10)], spacing=4)
    gaps = [math.dist(a, b) for a, b in zip(points, points[1:])]
    assert gaps == pytest.approx([10 / 3] * 3)
    assert points[-1] == (0, 10)


def test_trace_skips_repeated_corners():
    points = trace_corners([(0, 0), (0, 0), (0, 1)], spacing=1)
    assert points == [(0, 0), (0, 1)]


def test_trace_closes_when_first_corner_is_repeated():
    points = trace_corners([(0, 0), (0, 1), (1, 1), (1, 0), (0, 0)], spacing=1)
    assert points == [(0, 0), (0, 1), (1, 1), (1, 0), (0, 0)]


@pytest.mark.parametrize("spacing", [0, -1])
def test_trace_rejects_non_positive_spacing(spacing):
    with pytest.raises(ValueError):
        trace_corners([(0, 0), (0, 1)], spacing)


@pytest.mark.parametrize("corners", [[], [(0, 0)]])
def test_trace_rejects_too_few_corners(corners):
    with pytest.raises(ValueError):
        trace_corners(corners, spacing=1)
