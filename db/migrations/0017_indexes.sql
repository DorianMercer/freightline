CREATE INDEX idx_ship_status ON shipments(status);
CREATE INDEX idx_stop_route ON route_stops(route_id, seq);
CREATE INDEX idx_track_ship ON tracking_events(shipment_id);
