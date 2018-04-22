CREATE TABLE drivers (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  carrier_id INTEGER NOT NULL REFERENCES carriers(id),
  name TEXT NOT NULL,
  license_no TEXT,
  phone TEXT
);
