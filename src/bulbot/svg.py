import math

import numpy as np
from svgpathtools import Document, Line

CURVE_SAMPLES = 200
JOIN_TOLERANCE = 1e-6


def load_strokes(path, spacing):
    """Read an SVG file as a list of strokes, each a list of (row, col) points.

    A stroke is drawn without switching the LED off. Its points are evenly
    spaced, at most `spacing` apart, in SVG user units. Group transforms are
    applied; `viewBox` scaling and `<use>` elements are not.
    """
    if spacing <= 0:
        raise ValueError("spacing must be positive")

    strokes = []
    for svg_path in Document(str(path)).paths():
        for outline in _split_outlines(svg_path):
            stroke = _resample(outline, spacing)
            if stroke:
                strokes.append(stroke)
    return strokes


def _split_outlines(svg_path):
    """Flatten a path into lists of complex x+yj points, split at pen lifts."""
    outlines = []
    for segment in svg_path:
        # Straight lines need only their ends; curves become many short lines.
        samples = 2 if isinstance(segment, Line) else CURVE_SAMPLES
        points = [segment.point(t) for t in np.linspace(0, 1, samples)]
        if outlines and abs(outlines[-1][-1] - points[0]) < JOIN_TOLERANCE:
            outlines[-1].extend(points[1:])
        else:
            outlines.append(points)
    return outlines


def _resample(outline, spacing):
    """Return evenly spaced (row, col) points along a flattened outline."""
    outline = np.array(outline)
    travelled = np.concatenate([[0], np.cumsum(np.abs(np.diff(outline)))])
    length = travelled[-1]
    if length == 0:
        return []

    # The tiny margin keeps float noise from adding an extra gap.
    gaps = max(1, math.ceil(length / spacing - 1e-9))
    distances = np.linspace(0, length, gaps + 1)
    rows = np.interp(distances, travelled, outline.imag)
    cols = np.interp(distances, travelled, outline.real)
    return list(zip(rows.tolist(), cols.tolist()))
