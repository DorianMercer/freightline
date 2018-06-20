"""Business rules: quoting, dispatch, route sequencing, tracking and billing."""
from . import db


class CapacityError(Exception):
    pass


class TransitionError(Exception):
    pass


BASE_PER_KM_CENTS = 8
WEIGHT_PER_KG_CENTS = 5



def quote_amount(distance_km, weight_kg, surcharge_cents, sla_multiplier=1.0):
    base = int(distance_km * BASE_PER_KM_CENTS) + int(weight_kg * WEIGHT_PER_KG_CENTS) + surcharge_cents
    return int(round(base * sla_multiplier))  # SLA multiplier applied last


def make_quote(conn, customer_id, origin_zone_id, dest_zone_id, weight_kg, distance_km, sla_id=None):
    dest = db.get_zone(conn, dest_zone_id)
    surcharge = dest["surcharge_cents"] if dest else 0
    mult = 1.0
    if sla_id:
        sla = db.get_sla(conn, sla_id)
        mult = sla["multiplier"] if sla else 1.0
    amount = quote_amount(distance_km, weight_kg, surcharge, mult)
    quote = db.add_quote(conn, customer_id, origin_zone_id, dest_zone_id, weight_kg, amount)
    db.add_quote_line(conn, quote, "linehaul", int(distance_km * BASE_PER_KM_CENTS))
    db.add_quote_line(conn, quote, "weight", int(weight_kg * WEIGHT_PER_KG_CENTS))
    if surcharge:
        db.add_quote_line(conn, quote, "zone surcharge", surcharge)
    return quote, amount



def assign_to_route(conn, route_id, shipment_id):
    route = db.get_route(conn, route_id)
    if not route:
        raise ValueError("unknown route")
    ship = db.get_shipment(conn, shipment_id)
    if not ship:
        raise ValueError("unknown shipment")
    if route["vehicle_id"]:
        vehicle = db.get_vehicle(conn, route["vehicle_id"])
        used = db.route_load_kg(conn, route_id)
        if used + ship["weight_kg"] > vehicle["capacity_kg"]:
            raise CapacityError("vehicle %s over capacity on route (%.0f + %.0f > %.0f kg)" % (
                vehicle["plate"], used, ship["weight_kg"], vehicle["capacity_kg"]))
    seq = len(db.route_stops(conn, route_id)) + 1
    stop = db.add_stop(conn, route_id, shipment_id, seq)
    db.set_shipment_status(conn, shipment_id, "assigned")
    db.log_tracking(conn, shipment_id, "assigned", "route %d" % route_id)
    return stop



def sequence_stops(depot, stops):
    """Nearest-neighbour ordering from the depot over haversine distances.

    Returns the ordered stops and the total route distance in km. A greedy but
    effective heuristic for the travelling-salesman delivery ordering.
    """
    remaining = list(stops)
    order = []
    total = 0.0
    cur_lat, cur_lng = depot["lat"], depot["lng"]
    while remaining:
        nxt = min(remaining, key=lambda s: db.haversine_km(cur_lat, cur_lng, s["dest_lat"], s["dest_lng"]))
        total += db.haversine_km(cur_lat, cur_lng, nxt["dest_lat"], nxt["dest_lng"])
        order.append(nxt)
        remaining.remove(nxt)
        cur_lat, cur_lng = nxt["dest_lat"], nxt["dest_lng"]
    return order, round(total, 2)


def optimise_route(conn, route_id):
    route = db.get_route(conn, route_id)
    depot = db.get_depot(conn, route["depot_id"])
    stops = db.route_stops(conn, route_id)
    ordered, total = sequence_stops(depot, stops)
    for seq, stop in enumerate(ordered, start=1):
        conn.execute("UPDATE route_stops SET seq = ? WHERE id = ?", (seq, stop["id"]))
    db.set_route_total(conn, route_id, total)
    conn.commit()
    return total



FLOW = ["created", "assigned", "picked_up", "in_transit", "out_for_delivery", "delivered"]


def advance(conn, shipment_id, to_status, detail=""):
    ship = db.get_shipment(conn, shipment_id)
    if not ship:
        raise ValueError("unknown shipment")
    if to_status not in FLOW:
        raise TransitionError("unknown status: %s" % to_status)
    cur = FLOW.index(ship["status"]) if ship["status"] in FLOW else -1
    if FLOW.index(to_status) <= cur:
        raise TransitionError("cannot move %s -> %s" % (ship["status"], to_status))
    db.set_shipment_status(conn, shipment_id, to_status)
    db.log_tracking(conn, shipment_id, to_status, detail)
    return to_status



def bill_on_delivery(conn, shipment_id):
    ship = db.get_shipment(conn, shipment_id)
    if not ship:
        raise ValueError("unknown shipment")
    if ship["status"] != "delivered":
        raise TransitionError("shipment not delivered yet")
    return db.create_invoice(conn, ship["customer_id"], shipment_id, ship["quoted_cents"])


def bill_on_pickup(conn, shipment_id):
    # experiment: bill at pickup instead of delivery
    ship = db.get_shipment(conn, shipment_id)
    return db.create_invoice(conn, ship["customer_id"], shipment_id, ship["quoted_cents"])
