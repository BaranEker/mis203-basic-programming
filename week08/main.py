from cafe import MenuItem, Order, CATEGORIES
from storage import (MENU_FILE, load_menu, save_menu, append_order,
                    load_orders, write_report)


def take_order(menu):
    customer = input("Customer name: ").strip().replace("|", " ")
    if not customer:
        print("Customer name cannot be empty.")
        return
    order = Order(len(load_orders()) + 1, customer)

    while True:
        code = input("Item code (or done): ").strip().upper()
        if code == "DONE":
            break
        if code not in menu:
            print("Unknown code.")
            continue
        try:
            quantity = int(input("Quantity: ").strip())
        except ValueError:
            print("Enter a whole number.")
            continue
        if quantity < 1:
            print("Quantity must be at least 1.")
            continue
        item = menu[code]
        if order.add(item, quantity):
            print(f"Added: {quantity} x {item.name}")
        else:
            print(f"Not enough stock. Available: {item.stock}")

    if not order.lines:
        print("Order cancelled (no items).")
        return
    print(order.receipt())
    append_order(order)
    save_menu(menu)


def show_history():
    orders = load_orders()
    if not orders:
        print("No orders yet.")
        return
    for order_id, customer, items, total in orders:
        count = sum(items.values())
        print(f"{order_id} | {customer} | {count} items | {total:.2f} TRY")


def make_report(menu):
    orders = load_orders()
    if not orders:
        print("No orders yet.")
        return

    revenue = sum(o[3] for o in orders)
    sold = {}
    for _id, _cust, items, _total in orders:
        for code, qty in items.items():
            sold[code] = sold.get(code, 0) + qty

    best_code = max(sold, key=sold.get)
    best_name = menu[best_code].name if best_code in menu else best_code

    by_category = {cat: 0 for cat in CATEGORIES}
    for code, qty in sold.items():
        if code in menu:
            by_category[menu[code].category] += qty

    low = [f"{i.name} ({i.stock})" for i in menu.values() if i.stock < 5]

    lines = [
        "Campus Cafe Sales Report",
        f"Orders: {len(orders)}",
        f"Total revenue: {revenue:.2f} TRY",
        f"Average order: {revenue / len(orders):.2f} TRY",
        f"Best seller: {best_name} ({sold[best_code]} sold)",
        "Items sold by category:",
    ]
    for cat, qty in by_category.items():
        lines.append(f"  {cat}: {qty}")
    lines.append("Low stock: " + (", ".join(low) if low else "none"))

    for line in lines:
        print(line)
    write_report(lines)
    print("Report saved to data/report.txt")


def main():
    if not MENU_FILE.exists():
        print("data/menu.txt not found. Create it first.")
        return
    menu = load_menu()
    print(f"Campus Cafe Order Desk - {len(menu)} items loaded")

    while True:
        command = input("menu / order / history / report / quit: ").strip().lower()
        if command == "menu":
            for item in menu.values():
                print(item)
        elif command == "order":
            take_order(menu)
        elif command == "history":
            show_history()
        elif command == "report":
            make_report(menu)
        elif command == "quit":
            print("Goodbye.")
            break
        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()