"""Zone-pair rate card (cents per kg) with a sensible default."""
RATES = {
    ("NE", "NE"): 60,
    ("NE", "SW"): 110,
    ("SW", "NE"): 110,
    ("SW", "SW"): 60,
}
DEFAULT_RATE = 90


def rate_for(origin_code, dest_code):
    return RATES.get((origin_code, dest_code), DEFAULT_RATE)
