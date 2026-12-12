CATEGORIES = ("coffee", "tea", "food")


class MenuItem:
    def __init__(self, code, name, category, price, stock):
        self.code = code
        self.name = name
        self.category = category
        self.price = price
        self.stock = stock

    def can_sell(self, quantity):
        return 1 <= quantity <= self.stock

    def sell(self, quantity):
        if not self.can_sell(quantity):
            return False
        self.stock -= quantity
        return True

    def to_line(self):
        return f"{self.code}|{self.name}|{self.category}|{self.price:.2f}|{self.stock}"

    def __str__(self):
        return (f"{self.code:<4} {self.name:<12} {self.category:<7} "
                f"{self.price:>7.2f} TRY  (stock: {self.stock})")


class Order:
    def __init__(self, order_id, customer):
        self.order_id = order_id
        self.customer = customer
        self.lines = []  # (code, name, quantity, line_total)

    def add(self, item, quantity):
        if not item.sell(quantity):
            return False
        self.lines.append((item.code, item.name, quantity, item.price * quantity))
        return True

    def subtotal(self):
        return sum(line[3] for line in self.lines)

    def discount(self):
        sub = self.subtotal()
        return sub * 0.10 if sub >= 300 else 0

    def total(self):
        return self.subtotal() - self.discount()

    def to_line(self):
        quantities = {}
        for code, _name, qty, _total in self.lines:
            quantities[code] = quantities.get(code, 0) + qty
        pairs = ",".join(f"{c}:{q}" for c, q in quantities.items())
        return f"{self.order_id}|{self.customer}|{pairs}|{self.total():.2f}"

    def receipt(self):
        out = ["=" * 36,
            f"Order #{self.order_id} - {self.customer}",
               "-" * 36]
        for _code, name, qty, line_total in self.lines:
            out.append(f"{qty} x {name:<16}{line_total:>10.2f} TRY")
        out.append("-" * 36)
        out.append(f"{'Subtotal:':<22}{self.subtotal():>10.2f} TRY")
        out.append(f"{'Discount:':<22}{-self.discount():>10.2f} TRY")
        out.append(f"{'TOTAL:':<22}{self.total():>10.2f} TRY")
        out.append("=" * 36)
        return "\n".join(out)