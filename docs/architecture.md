# Architecture

`freightline.db` is the repository layer (SQL + haversine); `services` holds the
rules (quoting, dispatch with a capacity check, nearest-neighbour route sequencing,
tracking transitions and billing on delivery) and depends only on `db`; `web` and
`cli` are thin. Services are unit/integration tested against in-memory SQLite.
