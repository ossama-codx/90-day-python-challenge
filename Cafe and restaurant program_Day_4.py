# cafe and restaurant program

print("🍽️ deBritivo Café and Restaurant")

menu = {
    "pizza": {
        "margarita": 10,
        "robespierre": 5,
        "pepperoni": 6
    },
    "burger": {
        "classic": 8,
        "cheese": 9,
        "veggie": 7
    },
    "drinks": {
        "coffee": 4,
        "tea": 3,
        "juice": 5
    }
}

orders = []  # list to store the items ordered

# Outer for loop goes through each section (Pizza, Burger, Drinks)
for category, items in menu.items():
    print(f"\n{category}")              # section heading
    # Inner for loop: goes through each item inside that section
    for item_name, price in items.items():
        print(f"  {item_name} - ${price}")

# today i learned what is 'f factore' in print statement and how can be used
while True:
    print("\nWhich section would you like to order from? (Pizza, Burger, Drinks)")
    category = input("Your Order please! : ").lower()

    if category == "done":
        break
    if category not in menu:
        print("\nThat section doesn't exist.")          
    else:
        item = input(f"Which item from {category}? ").lower()

        if item not in menu[category]:
            print("\nSorry, we don't have that. Please pick from the menu.")
        else:
            price = menu[category][item]
            orders.append((item, price)) 
            print(f"\n{item} added to your order. ${price}")
            print("Type 'done' to finish your order.")  

    # Valid item will be added in list
    # orders.append((item, price)) Giving error even the wrong input get added to the list
    # print(f"Added {item} to your order.")

if orders == []:
    print("\nYou didn't order anything. Please come again!")
else:    
    while True:
        print("\nWould you like eat/drink here or will take with you? ")
        decision = input("Type 'here' or 'take away': ").lower()
        if decision == "here":
            print("Please have a seat while we prepare your order.")
            break
        elif decision == "take away":
            print("Great! Please wait we'll let you know once the order will be prepared.")
            break
        
print("\n   ---Your Order---")
total_bill = 0

for item, price in orders:
    print(f"   --- {item} - ${price} ---")
    total_bill = total_bill + price

print(f"\nTotal Items: {len(orders)}")
print(f"Total Bill: ${total_bill}")
print("\nThank you for visiting deBritivo Café ☕")
