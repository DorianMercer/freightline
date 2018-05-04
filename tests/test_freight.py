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

print("all tests passed")
