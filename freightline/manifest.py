"""Build a route manifest for a driver."""
from . import db


def manifest_rows(conn, route_id):
    rows = []
    for stop in db.route_stops(conn, route_id):
        rows.append({"seq": stop["seq"], "tracking_no": stop["tracking_no"],
                     "weight_kg": stop["weight_kg"]})
    return rows
