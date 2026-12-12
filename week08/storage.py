from pathlib import Path

from cafe import MenuItem, CATEGORIES

DATA = Path(__file__).resolve().parent / "data"
MENU_FILE = DATA / "menu.txt"
ORDERS_FILE = DATA / "orders.txt"
REPORT_FILE = DATA / "report.txt"


def load_menu():
    menu = {}
    with open(MENU_FILE, encoding="utf-8") as f:
        for number, raw in enumerate(f, start=1):
            line = raw.strip()
            if not line:
                continue
            parts = line.split("|")
            try:
                if len(parts) != 5:
                    raise ValueError
                code, name, category, price, stock = [p.strip() for p in parts]
                if category not in CATEGORIES:
                    raise ValueError
                item = MenuItem(code.upper(), name, category, float(price), int(stock))
            except ValueError:
                print(f"Skipped line {number}: {line}")
                continue
            menu[item.code] = item
    return menu


def save_menu(menu):
    DATA.mkdir(exist_ok=True)
    with open(MENU_FILE, "w", encoding="utf-8") as f:
        for item in menu.values():
            f.write(item.to_line() + "\n")


def append_order(order):
    DATA.mkdir(exist_ok=True)
    with open(ORDERS_FILE, "a", encoding="utf-8") as f:
        f.write(order.to_line() + "\n")


def load_orders():
    orders = []
    if not ORDERS_FILE.exists():
        return orders
    with open(ORDERS_FILE, encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line:
                continue
            try:
                order_id, customer, pairs, total = line.split("|")
                items = {}
                for pair in pairs.split(","):
                    code, qty = pair.split(":")
                    items[code] = items.get(code, 0) + int(qty)
                orders.append((int(order_id), customer, items, float(total)))
            except ValueError:
                continue
    return orders


def write_report(lines):
    DATA.mkdir(exist_ok=True)
    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")