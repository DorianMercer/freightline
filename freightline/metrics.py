"""Operational counters surfaced to monitoring."""
_counters = {}


def inc(name, by=1):
    _counters[name] = _counters.get(name, 0) + by


def snapshot():
    return dict(_counters)


def reset():
    _counters.clear()
