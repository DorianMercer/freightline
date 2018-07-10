"""Customer notifications for tracking milestones (kept independent of the web)."""
from . import db


MILESTONES = {"picked_up": "Your shipment has been picked up.",
              "out_for_delivery": "Your shipment is out for delivery.",
              "delivered": "Your shipment has been delivered."}


def notifications_for(conn, shipment_id):
    out = []
    for ev in db.tracking_history(conn, shipment_id):
        if ev["kind"] in MILESTONES:
            out.append({"at": ev["at"], "message": MILESTONES[ev["kind"]]})
    return out
