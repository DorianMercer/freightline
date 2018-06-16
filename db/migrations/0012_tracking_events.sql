CREATE TABLE tracking_events (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  shipment_id INTEGER NOT NULL REFERENCES shipments(id),
  kind TEXT NOT NULL,
  detail TEXT,
  at TEXT NOT NULL
);
