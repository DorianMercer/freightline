"""Operational reports."""
from . import db


def carrier_load(conn):
    rows = conn.execute(
        "SELECT ca.name, COUNT(rs.id) AS stops FROM routes r "
        "JOIN vehicles v ON r.vehicle_id = v.id JOIN carriers ca ON v.carrier_id = ca.id "
        "JOIN route_stops rs ON rs.route_id = r.id GROUP BY ca.id ORDER BY stops DESC")
    return [dict(r) for r in rows]


def daily_throughput(conn, day):
    row = conn.execute(
        "SELECT COUNT(*) AS n FROM shipments WHERE substr(created_at,1,10)=?", (day,)).fetchone()
    return {"day": day, "shipments": row["n"]}
