"""Shipping rates by zone."""

ZONES = {"local": 6.0, "national": 9.5, "international": 24.0}
PER_KG = {"local": 1.0, "national": 2.0, "international": 6.5}
FREE_SHIPPING_THRESHOLD = 100.0


def shipping_cost(zone: str, weight_kg: float, order_total: float = 0.0) -> float:
    """Return the shipping cost in dollars for one parcel."""
    if zone not in ZONES:
        raise ValueError(f"unknown zone: {zone!r}")
    if weight_kg <= 0:
        raise ValueError("weight must be positive")
    if zone == "local" and order_total >= FREE_SHIPPING_THRESHOLD:
        return 0.0
    return round(ZONES[zone] + PER_KG[zone] * weight_kg, 2)
