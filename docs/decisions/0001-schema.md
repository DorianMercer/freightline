# 0001 - Normalised logistics schema

## Status
Accepted

## Decision
Model carriers, vehicles, drivers, routes, stops, shipments and tracking as
separate tables rather than a denormalised "deliveries" blob.

## Consequences
Supports route sequencing, capacity checks and per-shipment tracking; more joins,
handled in the repository layer.
