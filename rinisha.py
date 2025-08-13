# Cafe Management System in Python

# Menu dictionary with item names and prices
menu = {
    "Coffee": 50,
    "Tea": 30,
    "Sandwich": 70,
    "Burger": 120,
    "Cake": 90
}

print("===== Welcome to Python Cafe =====")
print("Menu:")
for item, price in menu.items():
    print(f"{item}: ₹{price}")

order_list = []
total_bill = 0

while True:
    order = input("\nEnter the item you want to order (or type 'done' to finish): ").title()
    
    if order.lower() == 'done':
        break
    
    if order in menu:
        quantity = int(input(f"Enter quantity for {order}: "))
        cost = menu[order] * quantity
        total_bill += cost
        order_list.append((order, quantity, cost))
        print(f"Added {quantity} x {order} = ₹{cost}")
    else:
        print("Sorry, we don't have that item.")

print("\n===== Bill Summary =====")
for item, qty, cost in order_list:
    print(f"{item} x {qty} = ₹{cost}")
print(f"Total Bill: ₹{total_bill}")
print("Thank you for visiting Python Cafe!")
