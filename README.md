# freightline

A logistics platform for freight & last-mile delivery: customers request quotes,
shipments are dispatched onto routes (capacity-checked), routes are sequenced with
a nearest-neighbour heuristic, every shipment is tracked through its lifecycle, and
delivered shipments are billed.

## Stack
Python 3 (typed), Flask, SQLite. A 16-table schema is applied via per-table
migrations (`db/migrations/`). Clean layering:

```
freightline/
  db.py         repositories + haversine distance
  services.py   quoting, dispatch, route sequencing, tracking, billing
  reports.py    operational reports
  web.py        Flask routes (dispatch board, shipment, route, tracking)
  cli.py        admin commands
db/migrations/  schema
tests/          unit + integration tests
```

## Run

    pip install -e .
    python scripts/seed.py
    python -m freightline.web

## Test

    python tests/run.py
