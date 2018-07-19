"""Render a printable shipping label (text) for a shipment."""
from . import db


def label_text(conn, shipment_id):
    s = db.get_shipment(conn, shipment_id)
    cust = db.get_customer(conn, s["customer_id"])
    bars = "|" + "".join("|" if (ord(ch) % 2) else " " for ch in s["tracking_no"]) + "|"
    return "\n".join([
        "FREIGHTLINE",
        "TO: %s" % cust["name"],
        "TRACKING: %s" % s["tracking_no"],
        "WEIGHT: %.1f kg" % s["weight_kg"],
        bars,
    ])
