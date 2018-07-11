"""Flask UI (thin over the service layer)."""
from flask import Flask, render_template
import datetime

from . import db

app = Flask(__name__)
DB = "instance/freightline.db"


def conn():
    return db.connect(DB)


@app.route("/")
def board():
    c = conn()
    ctx = dict(stats=db.stats(c), shipments=db.shipments_by_status(c, "in_transit"))
    c.close()
    return render_template("board.html", **ctx)


@app.route("/track/<tracking_no>")
def track(tracking_no):
    c = conn()
    ship = db.shipment_by_tracking(c, tracking_no)
    history = db.tracking_history(c, ship["id"]) if ship else []
    c.close()
    return render_template("track.html", ship=ship, history=history)


if __name__ == "__main__":
    app.run(debug=True)
