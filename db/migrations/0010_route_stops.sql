CREATE TABLE route_stops (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  route_id INTEGER NOT NULL REFERENCES routes(id),
  shipment_id INTEGER NOT NULL REFERENCES shipments(id),
  seq INTEGER NOT NULL,
  arrived_at TEXT
);
