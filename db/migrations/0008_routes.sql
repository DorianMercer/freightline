CREATE TABLE routes (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  depot_id INTEGER NOT NULL REFERENCES depots(id),
  vehicle_id INTEGER REFERENCES vehicles(id),
  driver_id INTEGER REFERENCES drivers(id),
  run_date TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'planned',
  total_km REAL NOT NULL DEFAULT 0
);
