"""Estimated time of arrival from route distance."""
from . import db

DEFAULT_SPEED_KMH = 40.0


def estimate_hours(distance_km, speed_kmh=DEFAULT_SPEED_KMH):
    if speed_kmh <= 0:
        raise ValueError("speed must be positive")
    return round(distance_km / speed_kmh, 2)
