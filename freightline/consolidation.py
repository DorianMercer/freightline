"""Group pending shipments by destination zone to fill routes efficiently."""
from . import db


def group_by_zone(conn):
    groups = {}
    for s in db.shipments_by_status(conn, "created"):
        groups.setdefault(s["dest_zone_id"], []).append(s["id"])
    return groups
