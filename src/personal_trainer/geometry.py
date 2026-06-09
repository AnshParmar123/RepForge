"""Geometry helpers for pose calculations."""

from __future__ import annotations

import numpy as np


def calculate_angle(a: list[float], b: list[float], c: list[float]) -> float:
    """Return the angle in degrees formed by three 2D points."""
    point_a = np.array(a)
    point_b = np.array(b)
    point_c = np.array(c)

    radians = np.arctan2(point_c[1] - point_b[1], point_c[0] - point_b[0]) - np.arctan2(
        point_a[1] - point_b[1], point_a[0] - point_b[0]
    )
    angle = np.abs(radians * 180.0 / np.pi)

    if angle > 180.0:
        angle = 360 - angle

    return float(angle)
