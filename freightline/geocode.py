"""Approximate zone centroids for distance estimates when no exact point is given."""
ZONE_CENTROIDS = {
    "NE": (40.71, -74.00),
    "SW": (34.05, -118.24),
    "MW": (41.88, -87.63),
    "SE": (33.75, -84.39),
}


def centroid(zone_code):
    return ZONE_CENTROIDS.get(zone_code)
