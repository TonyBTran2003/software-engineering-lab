# Engineering tickets — Inventory Manager

All examples use a fresh inventory unless otherwise stated. Work in ticket order.

## BUG-003 — Checkout rejects final units

**Priority:** High  
**Report from stockroom operator:** A customer tried to purchase all five remaining USB cables, but checkout declined the transaction.

Acceptance criteria:
- Selling 5 of 5 units succeeds; stock becomes 0 and the SKU remains present.
- Selling 6 of 5 units fails without modifying stock.
- Selling 2 of 5 units succeeds; stock becomes 3.
- Selling 0 or a negative quantity fails without modifying stock.
- Inventory value reflects successful sales.

## BUG-004 — Unknown SKU crashes checkout

**Priority:** High  
**Report from support:** A mistyped product code sometimes terminates the checkout process instead of rejecting the sale.

Acceptance criteria:
- Selling one unit of an unknown SKU returns `False` rather than raising an exception.
- Selling from an empty inventory returns `False`.
- The inventory is unchanged after each rejected operation.
- Existing valid sales continue to work.

## BUG-005 — Invalid restock requests corrupt stock

**Priority:** High  
**Report from operations:** An accidental negative restock request decreased stock. Restock requests with zero units are also being accepted incorrectly.

Acceptance criteria:
- Restocking an existing SKU by 4 increases its quantity by 4 and returns `True`.
- Negative and zero restock quantities return `False` and leave inventory unchanged.
- Restocking an unknown SKU returns `False` and does not create a new item.
- Inventory value reflects successful restocks.

## FEAT-002 — Low-stock report

**Priority:** Normal  
**User story:** As a stockroom operator, I want a list of low-stock product codes so I can plan replenishment.

Implement `get_low_stock(inventory, threshold)` in `inventory.py`.

Acceptance criteria:
- Return a new list of SKU strings whose available quantities are less than or equal to the threshold.
- Return SKUs in ascending lexicographic order (Python's standard string order).
- Include products with zero stock.
- Return an empty list if no products qualify or the inventory is empty.
- A negative threshold raises `ValueError`. Zero is valid.
- The original inventory must not be modified.
- Integrate the report into `main.py`, using a threshold of 2.

For quantities CAB-100=5, ADP-200=3, HUB-300=2, a threshold of 2 yields `["HUB-300"]`. Add tests for unsorted insertion order, exact-threshold matches, empty inventory, negative threshold, and input preservation.

## Expected demo output after all tickets

```text
Initial inventory value: $170.00
Sale accepted: True
Restock accepted: False
Final inventory value: $130.00
Current stock:
  CAB-100: 0
  ADP-200: 3
  HUB-300: 2
Low-stock SKUs: ['CAB-100', 'HUB-300']
```

The low-stock report should appear after the current stock listing. You may use Python built-ins for this assignment.
