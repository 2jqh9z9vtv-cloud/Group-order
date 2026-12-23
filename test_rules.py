"""Four required boundary and special-case tests for Group Order."""
from rules import can_create, order_status

# LIMIT_CASES: boundary checks
LIMIT_CASES = [
    ((2, 100), True),       # TC1: minimum valid group and total
    ((1, 100), False),      # TC2: below minimum group size
]

# SPECIAL_CASES: minimum-order status checks
SPECIAL_CASES = [
    ((100,), "ready"),      # TC3: exactly the minimum total
    ((99.99,), "on_hold"),  # TC4: just below the minimum total
]


def test_limit_cases():
    for inputs, expected in LIMIT_CASES:
        assert can_create(*inputs) == expected


def test_special_cases():
    for inputs, expected in SPECIAL_CASES:
        assert order_status(*inputs) == expected


if __name__ == "__main__":
    test_limit_cases()
    test_special_cases()
    print("All 4 test cases passed.")
