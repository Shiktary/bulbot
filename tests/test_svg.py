import math

import pytest

from bulbot.svg import load_strokes


@pytest.fixture
def svg(tmp_path):
    def write(body):
        path = tmp_path / "drawing.svg"
        path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg">{body}</svg>')
        return path

    return write


def approx_points(points):
    return [pytest.approx(point) for point in points]


def gaps(points):
    return [math.dist(a, b) for a, b in zip(points, points[1:])]


def test_converts_x_y_to_row_col(svg):
    path = svg('<path d="M 10 50 L 12 50"/>')
    assert load_strokes(path, spacing=1) == [approx_points([(50, 10), (50, 11), (50, 12)])]


def test_pen_lift_starts_new_stroke(svg):
    path = svg('<path d="M 0 0 L 1 0 M 5 5 L 6 5"/>')
    assert load_strokes(path, spacing=1) == [
        approx_points([(0, 0), (0, 1)]),
        approx_points([(5, 5), (5, 6)]),
    ]


def test_corner_is_written_once(svg):
    path = svg('<path d="M 0 0 L 1 0 L 1 1"/>')
    assert load_strokes(path, spacing=1) == [approx_points([(0, 0), (0, 1), (1, 1)])]


def test_closed_path_returns_to_start(svg):
    (stroke,) = load_strokes(svg('<path d="M 0 0 L 4 0 L 4 4 Z"/>'), spacing=1)
    assert stroke[0] == pytest.approx(stroke[-1])


def test_group_transform_is_applied(svg):
    path = svg('<g transform="translate(100 20)"><path d="M 0 0 L 1 0"/></g>')
    assert load_strokes(path, spacing=1) == [approx_points([(20, 100), (20, 101)])]


def test_curve_is_sampled_by_distance(svg):
    # Uneven control points: equal steps in t would give very uneven gaps.
    (stroke,) = load_strokes(svg('<path d="M 0 0 C 0 0 0 0 100 100"/>'), spacing=2)
    assert max(gaps(stroke)) <= 2 + 1e-6
    assert min(gaps(stroke)) == pytest.approx(max(gaps(stroke)), rel=0.01)


def test_circle_stays_on_its_radius(svg):
    (stroke,) = load_strokes(svg('<circle cx="50" cy="30" r="20"/>'), spacing=1)
    assert [math.dist(p, (30, 50)) for p in stroke] == pytest.approx([20] * len(stroke), rel=1e-3)
    assert sum(gaps(stroke)) == pytest.approx(2 * math.pi * 20, rel=0.01)


def test_empty_drawing_has_no_strokes(svg):
    assert load_strokes(svg(""), spacing=1) == []


def test_rejects_non_positive_spacing(svg):
    with pytest.raises(ValueError):
        load_strokes(svg('<path d="M 0 0 L 1 0"/>'), spacing=0)


def test_tiny_segments_do_not_crowd_points(svg):
    tiny_steps = " ".join(f"L {i / 10} 0" for i in range(1, 101))
    (stroke,) = load_strokes(svg(f'<path d="M 0 0 {tiny_steps}"/>'), spacing=2)
    assert gaps(stroke) == pytest.approx([2] * 5)
