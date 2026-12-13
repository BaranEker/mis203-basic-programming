## Week 08

**AI Tool Used:** Claude (Anthropic)

**Tests:**

| # | Input | Result |
|---|-------|--------|
| 1 | Order 14 x T02 (Turkish Tea), subtotal 280 TRY | Discount 0.00, total 280.00 TRY (no discount below 300) |
| 2 | **Discount boundary:** order 15 x T02, subtotal exactly 300 TRY | Discount 30.00, total 270.00 TRY (10% discount applied at 300) |
| 3 | Order 7 x F01 (Cheesecake) when stock is 6 | `Not enough stock. Available: 6`, then `done` prints `Order cancelled (no items).` |

**Why three files?**
`cafe.py` has 
