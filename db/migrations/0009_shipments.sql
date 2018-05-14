CREATE TABLE shipments (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  tracking_no TEXT NOT NULL UNIQUE,
  customer_id INTEGER NOT NULL REFERENCES customers(id),
  origin_zone_id INTEGER NOT NULL REFERENCES zones(id),
  dest_zone_id INTEGER NOT NULL REFERENCES zones(id),
  weight_kg REAL NOT NULL,
  dest_lat REAL,
  dest_lng REAL,
  sla_id INTEGER REFERENCES sla_policies(id),
  status TEXT NOT NULL DEFAULT 'created',
  quoted_cents INTEGER NOT NULL DEFAULT 0,
  created_at TEXT NOT NULL
);
