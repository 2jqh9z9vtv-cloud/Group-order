"""Business rules for the Group Order system."""

MIN_PEOPLE = 2
MAX_PEOPLE = 6
MIN_TOTAL_SAR = 100.0


def can_create(people, total_sar):
    """Return True when an order meets the participant and minimum-value limits."""
    return (
        isinstance(people, int)
        and not isinstance(people, bool)
        and MIN_PEOPLE <= people <= MAX_PEOPLE
        and isinstance(total_sar, (int, float))
        and not isinstance(total_sar, bool)
        and total_sar >= MIN_TOTAL_SAR
    )


def order_status(total_sar):
    """Return 'ready' when the total meets SAR 100; otherwise return 'on_hold'."""
    if not isinstance(total_sar, (int, float)) or isinstance(total_sar, bool):
        return "on_hold"
    return "ready" if total_sar >= MIN_TOTAL_SAR else "on_hold"


def split_delivery_cost(delivery_cost, people):
    """Split delivery cost equally; return None for invalid inputs."""
    if (
        not isinstance(people, int)
        or isinstance(people, bool)
        or not MIN_PEOPLE <= people <= MAX_PEOPLE
    ):
        return None
    if (
        not isinstance(delivery_cost, (int, float))
        or isinstance(delivery_cost, bool)
        or delivery_cost < 0
    ):
        return None
    return round(delivery_cost / people, 2)
