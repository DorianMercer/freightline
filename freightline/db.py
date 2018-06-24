"""Data access (repositories) over the migration-defined schema."""
import datetime
import math
import os
import sqlite3
from typing import Dict, List, Optional


def _migrations_dir() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    for cand in (os.path.join(here, "db", "migrations"), os.path.join(here, "..", "db", "migrations")):
        if os.path.isdir(cand):
            return cand
    return os.path.join(here, "db", "migrations")


def connect(path: str = ":memory:") -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    mdir = _migrations_dir()
    for name in sorted(os.listdir(mdir)):
        if name.endswith(".sql"):
            with open(os.path.join(mdir, name)) as fh:
                conn.executescript(fh.read())
    conn.commit()
    return conn


def _now() -> str:
    return datetime.datetime.now().replace(microsecond=0).isoformat()


def haversine_km(a_lat, a_lng, b_lat, b_lng) -> float:
    r = 6371.0
    dlat = math.radians(b_lat - a_lat)
    dlng = math.radians(b_lng - a_lng)
    h = (math.sin(dlat / 2) ** 2 +
         math.cos(math.radians(a_lat)) * math.cos(math.radians(b_lat)) * math.sin(dlng / 2) ** 2)
    return 2 * r * math.asin(math.sqrt(h))



def add_customer(conn, name, email, phone=None, account_type="standard") -> int:
    cur = conn.execute(
        "INSERT INTO customers (name, email, phone, account_type, created_at) VALUES (?, ?, ?, ?, ?)",
        (name, email, phone, account_type, _now()))
    conn.commit()
    return cur.lastrowid


def get_customer(conn, customer_id) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM customers WHERE id = ?", (customer_id,)).fetchone()
    return dict(row) if row else None


def customers(conn) -> List[Dict]:
    return [dict(r) for r in conn.execute("SELECT * FROM customers ORDER BY name")]



def add_zone(conn, code, name, surcharge_cents=0) -> int:
    cur = conn.execute("INSERT INTO zones (code, name, surcharge_cents) VALUES (?, ?, ?)",
                       (code, name, surcharge_cents))
    conn.commit()
    return cur.lastrowid


def get_zone(conn, zone_id) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM zones WHERE id = ?", (zone_id,)).fetchone()
    return dict(row) if row else None



def add_depot(conn, name, lat, lng, zone_id=None) -> int:
    cur = conn.execute("INSERT INTO depots (name, zone_id, lat, lng) VALUES (?, ?, ?, ?)",
                       (name, zone_id, lat, lng))
    conn.commit()
    return cur.lastrowid


def get_depot(conn, depot_id) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM depots WHERE id = ?", (depot_id,)).fetchone()
    return dict(row) if row else None



def add_carrier(conn, name, scac=None, mode="road") -> int:
    cur = conn.execute("INSERT INTO carriers (name, scac, mode) VALUES (?, ?, ?)", (name, scac, mode))
    conn.commit()
    return cur.lastrowid


def carriers(conn) -> List[Dict]:
    return [dict(r) for r in conn.execute("SELECT * FROM carriers ORDER BY name")]



def add_vehicle(conn, carrier_id, plate, capacity_kg, vtype="van") -> int:
    cur = conn.execute(
        "INSERT INTO vehicles (carrier_id, plate, vtype, capacity_kg) VALUES (?, ?, ?, ?)",
        (carrier_id, plate, vtype, capacity_kg))
    conn.commit()
    return cur.lastrowid


def get_vehicle(conn, vehicle_id) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM vehicles WHERE id = ?", (vehicle_id,)).fetchone()
    return dict(row) if row else None



def add_driver(conn, carrier_id, name, license_no=None, phone=None) -> int:
    cur = conn.execute(
        "INSERT INTO drivers (carrier_id, name, license_no, phone) VALUES (?, ?, ?, ?)",
        (carrier_id, name, license_no, phone))
    conn.commit()
    return cur.lastrowid



def add_sla(conn, name, max_hours, multiplier=1.0) -> int:
    cur = conn.execute("INSERT INTO sla_policies (name, max_hours, multiplier) VALUES (?, ?, ?)",
                       (name, max_hours, multiplier))
    conn.commit()
    return cur.lastrowid


def get_sla(conn, sla_id) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM sla_policies WHERE id = ?", (sla_id,)).fetchone()
    return dict(row) if row else None



def add_quote(conn, customer_id, origin_zone_id, dest_zone_id, weight_kg, amount_cents) -> int:
    cur = conn.execute(
        "INSERT INTO quotes (customer_id, origin_zone_id, dest_zone_id, weight_kg, amount_cents, created_at) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        (customer_id, origin_zone_id, dest_zone_id, weight_kg, amount_cents, _now()))
    conn.commit()
    return cur.lastrowid


def add_quote_line(conn, quote_id, label, amount_cents) -> int:
    cur = conn.execute("INSERT INTO quote_lines (quote_id, label, amount_cents) VALUES (?, ?, ?)",
                       (quote_id, label, amount_cents))
    conn.commit()
    return cur.lastrowid


def quote_lines(conn, quote_id) -> List[Dict]:
    return [dict(r) for r in conn.execute(
        "SELECT * FROM quote_lines WHERE quote_id = ? ORDER BY id", (quote_id,))]


def accept_quote(conn, quote_id) -> None:
    conn.execute("UPDATE quotes SET status = 'accepted' WHERE id = ?", (quote_id,))
    conn.commit()



def add_shipment(conn, tracking_no, customer_id, origin_zone_id, dest_zone_id, weight_kg,
                 dest_lat=None, dest_lng=None, sla_id=None, quoted_cents=0) -> int:
    cur = conn.execute(
        "INSERT INTO shipments (tracking_no, customer_id, origin_zone_id, dest_zone_id, weight_kg, "
        "dest_lat, dest_lng, sla_id, quoted_cents, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (tracking_no, customer_id, origin_zone_id, dest_zone_id, weight_kg, dest_lat, dest_lng,
         sla_id, quoted_cents, _now()))
    conn.commit()
    return cur.lastrowid


def get_shipment(conn, shipment_id) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM shipments WHERE id = ?", (shipment_id,)).fetchone()
    return dict(row) if row else None


def shipment_by_tracking(conn, tracking_no) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM shipments WHERE tracking_no = ?", (tracking_no,)).fetchone()
    return dict(row) if row else None


def set_shipment_status(conn, shipment_id, status) -> None:
    conn.execute("UPDATE shipments SET status = ? WHERE id = ?", (status, shipment_id))
    conn.commit()


def shipments_by_status(conn, status) -> List[Dict]:
    return [dict(r) for r in conn.execute(
        "SELECT * FROM shipments WHERE status = ? ORDER BY created_at DESC", (status,))]



def add_item(conn, shipment_id, description, qty=1, weight_kg=0) -> int:
    cur = conn.execute(
        "INSERT INTO shipment_items (shipment_id, description, qty, weight_kg) VALUES (?, ?, ?, ?)",
        (shipment_id, description, qty, weight_kg))
    conn.commit()
    return cur.lastrowid


def shipment_items(conn, shipment_id) -> List[Dict]:
    return [dict(r) for r in conn.execute(
        "SELECT * FROM shipment_items WHERE shipment_id = ?", (shipment_id,))]



def add_route(conn, depot_id, run_date, vehicle_id=None, driver_id=None) -> int:
    cur = conn.execute(
        "INSERT INTO routes (depot_id, vehicle_id, driver_id, run_date) VALUES (?, ?, ?, ?)",
        (depot_id, vehicle_id, driver_id, run_date))
    conn.commit()
    return cur.lastrowid


def get_route(conn, route_id) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM routes WHERE id = ?", (route_id,)).fetchone()
    return dict(row) if row else None


def set_route_status(conn, route_id, status) -> None:
    conn.execute("UPDATE routes SET status = ? WHERE id = ?", (status, route_id))
    conn.commit()


def set_route_total(conn, route_id, total_km) -> None:
    conn.execute("UPDATE routes SET total_km = ? WHERE id = ?", (total_km, route_id))
    conn.commit()



def add_stop(conn, route_id, shipment_id, seq) -> int:
    cur = conn.execute("INSERT INTO route_stops (route_id, shipment_id, seq) VALUES (?, ?, ?)",
                       (route_id, shipment_id, seq))
    conn.commit()
    return cur.lastrowid


def route_stops(conn, route_id) -> List[Dict]:
    rows = conn.execute(
        "SELECT rs.*, s.tracking_no, s.weight_kg, s.dest_lat, s.dest_lng FROM route_stops rs "
        "JOIN shipments s ON rs.shipment_id = s.id WHERE rs.route_id = ? ORDER BY rs.seq", (route_id,))
    return [dict(r) for r in rows]


def route_load_kg(conn, route_id) -> float:
    row = conn.execute(
        "SELECT COALESCE(SUM(s.weight_kg), 0) AS load FROM route_stops rs "
        "JOIN shipments s ON rs.shipment_id = s.id WHERE rs.route_id = ?", (route_id,)).fetchone()
    return float(row["load"])



def log_tracking(conn, shipment_id, kind, detail="") -> None:
    conn.execute("INSERT INTO tracking_events (shipment_id, kind, detail, at) VALUES (?, ?, ?, ?)",
                 (shipment_id, kind, detail, _now()))
    conn.commit()


def tracking_history(conn, shipment_id) -> List[Dict]:
    return [dict(r) for r in conn.execute(
        "SELECT * FROM tracking_events WHERE shipment_id = ? ORDER BY id", (shipment_id,))]



def create_invoice(conn, customer_id, shipment_id, amount_cents) -> int:
    cur = conn.execute(
        "INSERT INTO invoices (customer_id, shipment_id, amount_cents, created_at) VALUES (?, ?, ?, ?)",
        (customer_id, shipment_id, amount_cents, _now()))
    conn.commit()
    return cur.lastrowid


def open_invoices(conn) -> List[Dict]:
    rows = conn.execute(
        "SELECT i.*, c.name AS customer FROM invoices i JOIN customers c ON i.customer_id = c.id "
        "WHERE i.status = 'open' ORDER BY i.id DESC")
    return [dict(r) for r in rows]


def pay_invoice(conn, invoice_id, method="invoice") -> None:
    inv = conn.execute("SELECT * FROM invoices WHERE id = ?", (invoice_id,)).fetchone()
    conn.execute("INSERT INTO payments (invoice_id, amount_cents, method, at) VALUES (?, ?, ?, ?)",
                 (invoice_id, inv["amount_cents"], method, _now()))
    conn.execute("UPDATE invoices SET status = 'paid' WHERE id = ?", (invoice_id,))
    conn.commit()



def stats(conn) -> Dict:
    def one(sql):
        return conn.execute(sql).fetchone()[0]
    return {
        "shipments": one("SELECT COUNT(*) FROM shipments"),
        "in_transit": one("SELECT COUNT(*) FROM shipments WHERE status='in_transit'"),
        "delivered": one("SELECT COUNT(*) FROM shipments WHERE status='delivered'"),
        "open_invoices": one("SELECT COUNT(*) FROM invoices WHERE status='open'"),
        "revenue_due": one("SELECT COALESCE(SUM(amount_cents),0) FROM invoices WHERE status='open'"),
    }
