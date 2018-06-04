# Route sequencing

Stops are ordered with a nearest-neighbour heuristic over great-circle (haversine)
distances from the depot: repeatedly hop to the closest unvisited stop. It is greedy
and fast (O(n^2)); good enough for last-mile runs of a few dozen stops. The total
distance is stored on the route. See `services.sequence_stops`.
