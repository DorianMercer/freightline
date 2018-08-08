"""Classify a failed-delivery code into the next operational action."""
ACTIONS = {
    "customer_absent": "reattempt_next_day",
    "address_invalid": "return_to_depot",
    "refused": "return_to_sender",
    "damaged": "open_claim",
}


def next_action(code):
    return ACTIONS.get(code, "manual_review")
