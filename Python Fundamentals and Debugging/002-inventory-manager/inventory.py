def restock(inventory, sku, quantity):
    if sku not in inventory:
        return False

    inventory[sku]["quantity"] += quantity
    return True


def sell(inventory, sku, quantity):
    if quantity <= 0:
        return False

    item = inventory[sku]
    if quantity >= item["quantity"]:
        return False

    item["quantity"] -= quantity
    return True


def get_inventory_value(inventory):
    total = 0
    for item in inventory.values():
        total += item["quantity"] * item["price_cents"]
    return total
