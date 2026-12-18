orders = []
def add_order(name, item):
    name = name.strip()
    item = item.strip()
    if name == "" or item == "":
        print("Invalid order: name and item are required.")
        return
    orders.append([name, item])
    print("Added:", name, "-", item)
def serve_order():
    if len(orders) == 0:
        print("No orders waiting.")
        return
    order = orders.pop(0)
    print("Serving:", order[0], "-", order[1])
def show_orders():
    print("Waiting:", len(orders))
    for i in range(len(orders)):
        print(i + 1, orders[i][0], "-", orders[i][1])
add_order("Sara", "Latte")
add_order("Omar", "Espresso")
add_order("Mona", "Croissant")
show_orders()
serve_order()
add_order("Ali", "Matcha")
show_orders()
serve_order()
serve_order()
serve_order()
serve_order()
add_order("   ", "Tea")
add_order("Nadia", "")
