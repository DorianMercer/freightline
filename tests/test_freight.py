from freightline import db, services


def check(c, m):
    if not c:
        raise SystemExit("FAIL: " + m)


conn = db.connect()
cust = db.add_customer(conn, "Acme Retail", "ops@acme.test")
zo = db.add_zone(conn, "NE", "North East", 0)
zd = db.add_zone(conn, "SW", "South West", 500)
depot = db.add_depot(conn, "Hub 1", 40.0, -74.0, zo)
carrier = db.add_carrier(conn, "FastFreight", "FAST")
veh = db.add_vehicle(conn, carrier, "VAN-1", 1000.0)
sla = db.add_sla(conn, "Next day", 24, 1.4)

q, amount = services.make_quote(conn, cust, zo, zd, 50.0, 120.0, sla)
check(amount > 0, "quote produced")
check(len(db.quote_lines(conn, q)) == 3, "quote has linehaul, weight and surcharge lines")
base = services.quote_amount(100.0, 10.0, 0, 1.0)
check(base == 100 * 8 + 10 * 5, "quote pricing formula")

s = db.add_shipment(conn, "FL0001", cust, zo, zd, 50.0, dest_lat=40.7, dest_lng=-73.9, sla_id=sla, quoted_cents=amount)
db.add_item(conn, s, "Pallet of goods", 2, 50.0)
check(db.shipment_by_tracking(conn, "FL0001")["id"] == s, "lookup by tracking number")
check(len(db.shipment_items(conn, s)) == 1, "shipment item recorded")

route = db.add_route(conn, depot, "2018-06-01", vehicle_id=veh)
services.assign_to_route(conn, route, s)
check(db.get_shipment(conn, s)["status"] == "assigned", "shipment assigned")
big = db.add_shipment(conn, "FL0002", cust, zo, zd, 2000.0, dest_lat=41.0, dest_lng=-73.0)
try:
    services.assign_to_route(conn, route, big)
    check(False, "over-capacity assignment should fail")
except services.CapacityError:
    pass

s2 = db.add_shipment(conn, "FL0003", cust, zo, zd, 10.0, dest_lat=40.1, dest_lng=-74.1)
s3 = db.add_shipment(conn, "FL0004", cust, zo, zd, 10.0, dest_lat=41.5, dest_lng=-72.0)
r2 = db.add_route(conn, depot, "2018-06-02")
db.add_stop(conn, r2, s3, 1)
db.add_stop(conn, r2, s2, 2)
total = services.optimise_route(conn, r2)
ordered = db.route_stops(conn, r2)
check(ordered[0]["tracking_no"] == "FL0003", "nearest stop sequenced first")
check(total > 0, "route distance computed")

services.advance(conn, s, "picked_up")
services.advance(conn, s, "in_transit")
check(db.get_shipment(conn, s)["status"] == "in_transit", "status advanced")
try:
    services.advance(conn, s, "created")
    check(False, "backwards transition should fail")
except services.TransitionError:
    pass
check(len(db.tracking_history(conn, s)) >= 3, "tracking history logged")

services.advance(conn, s, "out_for_delivery")
services.advance(conn, s, "delivered")
inv = services.bill_on_delivery(conn, s)
check(len(db.open_invoices(conn)) == 1, "invoice opened on delivery")
db.pay_invoice(conn, inv)
check(len(db.open_invoices(conn)) == 0, "invoice paid")

st = db.stats(conn)
check(st["shipments"] >= 1, "stats shipments")
check(st["delivered"] >= 1, "stats delivered")

print("all tests passed")
