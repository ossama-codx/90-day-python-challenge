# deBritivo Inventory Management System

print("Inventory Management System")
stock = {
    "hoodie": 20,
    "tshirt": 35,
    "cap": 15
}
options = (
    "View Inventory",
    "Sell Product",
    "Add Stock",
    "Exit"
)

print("Welcome to the Inventory Management System!")
print("===== Inventory Manager =====")

print("\n Available Options:")
for i, option in enumerate(options, start=1):
    print(f"{i}. {option}")
# orders = []  # list to store the items ordered
while True:
    #for option in enumerate(options, start=1):
        #print(f"{option[0]}. {option[1]}")
        selection = input("\nSelect an option (1-4): ")
        if selection == "1":
            print("\n--- Inventory ---")
            for item, quantity in stock.items():
                print(f"{item}: {quantity}")

        elif selection == "2":
            print("\n--- Sell Product ---")
            while True:
                input_item = input("Which product: ").lower()
                if input_item not in stock:
                    print(f"{input_item} ERROR! There is no such product in stock.")
                    continue
                else:
                    input_quantity = int(input("How many: "))
                    if input_quantity > stock.get(input_item, 0):
                        print(f"Not enough {input_item}s in stock.")
                    else:
                        stock[input_item] -= input_quantity
                        print(f"Sold {input_quantity} {input_item}s.")
                        print(f"Stock updated: {input_item}: {stock[input_item]}")

                        choice = input("\nDo you want sell another product(yes) or exit to main menu : ").lower()
                        if choice == "yes":
                            continue
                        elif choice == "exit": 
                            break
    
                break                         
                   
        elif selection == "3":
            print("\n--- Add Stock ---")
            while True:
                input_item = input("\nWhich product: ").lower()
                input_quantity = int(input("How many are arriving: "))
                if input_quantity < 0:
                    print("Cannot add negative stock.")
                    continue
                if input_item in stock:
                    stock[input_item] += input_quantity
                    print(f"Added {input_quantity} {input_item}s. New stock: {stock[input_item]}")
                else:
                    #if input_item not in stock:
                        print(f"{input_item} is not in stock. Do you want to add it as a new product?")
                        choice = input("Yes or No : ").lower()
                        if choice != "yes":
                            print("Product not added.")
                            break
                        else:
                            print(f"\n{input_item} Adding it as a new product.")
                            stock[input_item] = input_quantity  
                            print(f"{input_quantity} {input_item}s added to stock.")
                            for item, quantity in stock.items():
                                print(f"{item}: {quantity}")

                            choice = input("\nYou can add more products or exit to main menu : ").lower()
                            if choice == "more":
                                continue
                            elif choice == "exit":
                                break
                break
           
        elif selection == "4":
            print("\n--- Final Inventory Report ---")
            for item, quantity in stock.items():
                print(f"{item}: {quantity}")

            print("Exiting...")
            break
            for item, quantity in stock.items():
                if stock[item] <= 5:    
                    print(f"{item} are getting out of stock.") 
                    print("Please add more stock to avoid running out of stock.")
        else:
            print("Invalid option. Please try again.")
            break