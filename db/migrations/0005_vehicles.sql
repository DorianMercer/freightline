CREATE TABLE vehicles (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  carrier_id INTEGER NOT NULL REFERENCES carriers(id),
  plate TEXT NOT NULL,
  vtype TEXT NOT NULL DEFAULT 'van',
  capacity_kg REAL NOT NULL
);
