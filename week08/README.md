## Week 08

**AI Tool Used:** Claude (Anthropic)

**Prompt Used:**
> <BURAYA KENDİ YAZDIĞIN ANA PROMPT'U YAPIŞTIR. Ödev metnini Claude'a verip "bunu acil yapacağız" demiştin; gerçekten ne yazdıysan onu koy.>

**What did you change?**
I checked the program against the assignment text and tested it myself. I changed <BURAYA GERÇEKTEN DEĞİŞTİRDİĞİN ŞEYİ YAZ, örn. receipt/__str__ formatını örnek çıktıya göre düzelttim>.

**Tests:**

| # | Input | Result |
|---|-------|--------|
| 1 | Order 14 x T02 (Turkish Tea), subtotal 280 TRY | Discount 0.00, total 280.00 TRY (no discount below 300) |
| 2 | **Discount boundary:** order 15 x T02, subtotal exactly 300 TRY | Discount 30.00, total 270.00 TRY (10% discount applied at 300) |
| 3 | Order 7 x F01 (Cheesecake) when stock is 6 | `Not enough stock. Available: 6`, then `done` prints `Order cancelled (no items).` |

**Why three files?**
`cafe.py` has the classes (MenuItem and Order) and the rules like stock and discount. `storage.py` only reads and writes the text files, and `main.py` only handles the menu and user input. It is better than one long file because each file has one job, so it is easier to find a bug or change a rule (for example the discount limit) in one place.