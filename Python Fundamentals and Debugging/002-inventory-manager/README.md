# Assignment 002 — Inventory Manager

**Phase 01:** Python Fundamentals and Debugging  
**Difficulty:** Beginner+  
**Version:** 0.2.0 (starter)  
**Estimated practice time:** 35–60 minutes  
**System:** Fictional electronics stockroom application

## Internal technical documentation

Inventory Manager tracks available electronics in a small stockroom. Operators can record sales, restock products, and view the total value of available stock. All data lives in memory; changes are lost when the program exits. There is no database or external dependency.

### Data model

Inventory is a dictionary keyed by a unique, case-sensitive product SKU (stock keeping unit). Each value is a dictionary with three fields:

```python
inventory = {
    "CAB-100": {
        "name": "USB cable",
        "quantity": 5,
        "price_cents": 800,
    }
}
```

`quantity` is a nonnegative integer. `price_cents` is a nonnegative integer representing unit price in cents. Monetary calculations use integer cents to avoid floating-point rounding issues. SKU arguments are strings; quantity and threshold arguments are integers. Other argument types are outside the scope of this assignment.

### Function contracts

| Function | Expected behavior |
|---|---|
| `restock(inventory, sku, quantity)` | For an existing SKU and strictly positive quantity, increase stock by that quantity and return `True`. Otherwise return `False`, leaving inventory unchanged. |
| `sell(inventory, sku, quantity)` | For an existing SKU and strictly positive quantity no larger than available stock, decrease stock and return `True`. Otherwise return `False`, leaving inventory unchanged. A product with zero stock remains in the dictionary. |
| `get_inventory_value(inventory)` | Return the sum of each product's unit price in cents multiplied by its available quantity, or `0` for an empty inventory. Do not mutate inventory. |

Rejected operations must never partially modify the inventory. Valid operations modify the passed-in dictionary directly. Unknown SKUs must not be created by either operation.

### Files and commands

- `inventory.py`: Business logic.
- `main.py`: Demonstration entry point.
- `test_inventory.py`: A smoke test and starter test fixture.
- `TICKETS.md`: Assigned engineering tickets and acceptance criteria.

Python 3 is sufficient. From this folder:

```bash
python3 main.py
python3 test_inventory.py
```

The starter smoke test passes but is incomplete. The codebase contains intentional defects. A passing smoke test does not mean the reported bugs are resolved.

## Development workflow

1. Read this document and TICKETS.md. Record the starter output.
2. Save the unmodified starter code in Git so the baseline is preserved.
3. Create an assignment branch for your changes.
4. Complete one ticket at a time. For bug tickets, reproduce the problem with a failing regression test before fixing it.
5. Verify that the new test and previous tests pass, then commit that ticket separately.
6. Implement the feature and its tests. Review the full changes before submitting.

Use a fresh inventory fixture for each independent test: the operations modify inventory in place. Write your own regression tests. No solution code is provided.

## Definition of done

All acceptance criteria in TICKETS.md are met, existing behavior is preserved, and each ticket has a separate commit. Be prepared to explain the root cause, fix, tests, and complexity of the new feature.
