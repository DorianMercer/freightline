CREATE TABLE quotes (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  customer_id INTEGER NOT NULL REFERENCES customers(id),
  origin_zone_id INTEGER NOT NULL REFERENCES zones(id),
  dest_zone_id INTEGER NOT NULL REFERENCES zones(id),
  weight_kg REAL NOT NULL,
  amount_cents INTEGER NOT NULL,
  status TEXT NOT NULL DEFAULT 'open',
  created_at TEXT NOT NULL
);
