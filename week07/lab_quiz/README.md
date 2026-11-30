# Week 7 Lab: Inventory Desk with Dictionaries

## Program

`lab07_inventory_desk.py` is a small inventory program for a shop. The products are stored in a dictionary called `products`. The key of each item is the product code, for example `"A101"`, and the value is another dictionary with the `name`, `price` and `stock` of that product. The program has four functions: `show_stock()` prints all products, `sell_item()` sells a given quantity and prints the total price, `restock_item()` adds new stock, and `print_report()` prints the stock value of every product and the total value of the inventory. At the end, a `while True` loop reads a command from the user (`show`, `sell`, `restock`, `report` or `quit`) and calls the matching function.

## Why a Dictionary Inside a Dictionary

Task 1 says to key the products by product code. So the outer dictionary uses the code as the key, and each product is a small dictionary. To reach a value I first use the code and then the info key, for example `products["A101"]["stock"]`. With a list I would have to remember the index of every product, but with the code I can find the right product directly.

## How sell_item() Works

The function checks three cases in this order. First it checks `if code in products`, because a missing code would cause a `KeyError` if I looked at the stock first. Then it checks if the stock is at least the quantity. If both are fine, it reduces the stock with `-=`, calculates `total = price * quantity` and prints it. If the code does not exist or the stock is not enough, it only prints a message and nothing is sold.

## Why input() and int()

The menu uses `input()`, which always returns a string. So I convert the quantity with `int()`. Before that I use `isdigit()`, so a wrong input like `abc` does not crash the program.

## Expected Output

| Step | Result |
|---|---|
| `show` at the start | 3 products (A101, B202, C303) |
| `sell` A101, 3 | Sold 3 x Laptop. Total price: 15000 |
| `show` after the sale | A101 stock is 7 |
| `sell` C303, 500 | Not enough stock available. |
| `sell` Z999, 1 | Product code not found |
| `restock` B202, 50 | B202 stock is 100 |
| `report` | Total inventory value is calculated from price x stock |

## Test I Ran

I ran the program and sold 3 Laptops with code A101. The stock went from 10 to 7 and the total price was 15000. Then I tried to sell 500 Mouse (C303), and the program printed "Not enough stock available." and the stock stayed 200. I also tried the code `Z999` and the program printed "Product code not found" without crashing.

## What I Changed After Testing

My first version of `sell_item()` printed `products[code]['price']`, which is the price of only one item, so selling 3 Laptops printed 5000 instead of 15000. I fixed it by creating a `total` variable with `price * quantity` before the `print` line. I also changed my first message to `Sold 3 x Laptop. Total price: 15000` so it is easier to read.