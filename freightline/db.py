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
