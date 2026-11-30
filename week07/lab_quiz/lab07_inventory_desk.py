products = {
    "A101": {"name": "Laptop", "price": 5000, "stock": 10},
    "B202": {"name": "Keyboard", "price": 200, "stock": 50},
    "C303": {"name": "Mouse", "price": 100, "stock": 200},
}


def show_stock(products):
    for code, info in products.items():
        print(f"Product Code: {code}, Name: {info['name']}, Price: {info['price']}, Stock: {info['stock']}")


def sell_item(products, code, quantity):
    if code in products:
        if products[code]["stock"] >= quantity:
            products[code]["stock"] -= quantity
            total = products[code]["price"] * quantity
            print(f"Sold {quantity} x {products[code]['name']}. Total price: {total}")
        else:
            print("Not enough stock available.")
    else:
        print("Product code not found")


def restock_item(products, code, quantity):
    if code in products:
        products[code]["stock"] += quantity
        print(f"Restocked {quantity} x {products[code]['name']}. New stock: {products[code]['stock']}")
    else:
        print("Product code not found")


def print_report(products):
    grand_total = 0
    for code, info in products.items():
        value = info["price"] * info["stock"]
        grand_total += value
        print(f"{code} - {info['name']}: stock value = {value}")
    print(f"Total inventory value: {grand_total}")


# command menu
while True:
    command = input("Command (show, sell, restock, report, quit): ").lower()

    if command == "show":
        show_stock(products)
    elif command == "sell":
        code = input("Product code: ")
        quantity = input("Quantity: ")
        if quantity.isdigit():
            sell_item(products, code, int(quantity))
        else:
            print("Quantity must be a positive number.")
    elif command == "restock":
        code = input("Product code: ")
        quantity = input("Quantity: ")
        if quantity.isdigit():
            restock_item(products, code, int(quantity))
        else:
            print("Quantity must be a positive number.")
    elif command == "report":
        print_report(products)
    elif command == "quit":
        print("Goodbye!")
        break
    else:
        print("Unknown command.")