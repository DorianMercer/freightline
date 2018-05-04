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
