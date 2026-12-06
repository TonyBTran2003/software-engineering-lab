from inventory import get_inventory_value, restock, sell


def main():
    inventory = {
        "CAB-100": {"name": "USB cable", "quantity": 5, "price_cents": 800},
        "ADP-200": {"name": "Power adapter", "quantity": 3, "price_cents": 2000},
        "HUB-300": {"name": "USB hub", "quantity": 2, "price_cents": 3500},
    }

    print(f"Initial inventory value: ${get_inventory_value(inventory) / 100:.2f}")
    print(f"Sale accepted: {sell(inventory, 'CAB-100', 5)}")
    print(f"Restock accepted: {restock(inventory, 'ADP-200', -2)}")
    print(f"Final inventory value: ${get_inventory_value(inventory) / 100:.2f}")
    print("Current stock:")
    for sku, item in inventory.items():
        print(f"  {sku}: {item['quantity']}")


if __name__ == "__main__":
    main()
