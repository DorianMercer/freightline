"""A tiny JSON-style API surface over the repositories (framework-agnostic)."""
from . import db


def get_shipment(conn, tracking_no):
    s = db.shipment_by_tracking(conn, tracking_no)
    if not s:
        return {"error": "not found"}, 404
    history = [{"kind": e["kind"], "at": e["at"]} for e in db.tracking_history(conn, s["id"])]
    return {"tracking_no": s["tracking_no"], "status": s["status"], "history": history}, 200


def board(conn):
    return {"stats": db.stats(conn)}, 200
