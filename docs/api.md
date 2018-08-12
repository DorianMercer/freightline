# API

- `api.get_shipment(conn, tracking_no)` -> status + tracking history
- `api.board(conn)` -> operational stats

The web layer (`web.py`) and any HTTP framework can wrap these; they return a
`(body, status)` tuple and never raise for the not-found case.
