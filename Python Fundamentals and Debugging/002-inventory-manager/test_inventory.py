from inventory import get_inventory_value, restock, sell


def make_inventory():
    return {
        "CAB-100": {"name": "USB cable", "quantity": 5, "price_cents": 800},
        "ADP-200": {"name": "Power adapter", "quantity": 3, "price_cents": 2000},
        "HUB-300": {"name": "USB hub", "quantity": 2, "price_cents": 3500},
    }


# Starter smoke test. Add independent regression and feature tests below.
assert get_inventory_value(make_inventory()) == 17000

print("All tests passed!")
