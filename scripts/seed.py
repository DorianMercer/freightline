import os
from freightline import db, services

os.makedirs("instance", exist_ok=True)
conn = db.connect("instance/freightline.db")
cust = db.add_customer(conn, "Acme Retail", "ops@acme.test")
zo = db.add_zone(conn, "NE", "North East")
zd = db.add_zone(conn, "SW", "South West", 500)
depot = db.add_depot(conn, "Hub 1", 40.0, -74.0, zo)
print("seeded instance/freightline.db")
