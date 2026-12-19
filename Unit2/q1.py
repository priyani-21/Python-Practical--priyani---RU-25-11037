import datetime

inventory = {
    1: {"name": "Pen", "price": 10, "stock": 20},
    2: {"name": "Book", "price": 50, "stock": 10},
    3: {"name": "Bag", "price": 500, "stock": 5}
}

cart = []
total = 0

while True:
    print("\n1. Show Items")
    print("2. Buy Item")
    print("3. Generate Bill")
    print("4. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        for k, v in inventory.items():
            print(k, v)

    elif ch == 2:
        code = int(input("Enter item code: "))
        qty = int(input("Enter quantity: "))

        if code in inventory and qty > 0 and qty <= inventory[code]["stock"]:
            item = inventory[code]
            cart.append(item["name"])
            total += item["price"] * qty
            item["stock"] -= qty
            print("Item added")
        else:
            print("Invalid item or stock")

    elif ch == 3:
        print("Items:", cart)
        print("Total:", total)
        print("Date:", datetime.datetime.now())

    elif ch == 4:
        break