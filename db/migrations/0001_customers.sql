CREATE TABLE customers (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  email TEXT NOT NULL UNIQUE,
  phone TEXT,
  account_type TEXT NOT NULL DEFAULT 'standard',
  created_at TEXT NOT NULL
);
