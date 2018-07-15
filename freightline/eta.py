"""Estimated time of arrival from route distance."""
from . import db

DEFAULT_SPEED_KMH = 40.0


def estimate_hours(distance_km, speed_kmh=DEFAULT_SPEED_KMH):
    if speed_kmh <= 0:
        raise ValueError("speed must be positive")
    return round(distance_km / speed_kmh, 2)


def route_eta_hours(conn, route_id, speed_kmh=DEFAULT_SPEED_KMH):
    route = db.get_route(conn, route_id)
    stops = len(db.route_stops(conn, route_id))
    # add a fixed dwell time per stop on top of the driving time
    return round(estimate_hours(route["total_km"], speed_kmh) + stops * 0.1, 2)
