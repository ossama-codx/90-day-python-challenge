# cinemaseats
print("Mega show - dB stdios")

ticket_prices = {
    "standard": 10,
    "premium": 15,
    "vip": 25
}

seats_available = {
    "standard": 20,
    "premium": 10,
    "vip": 5
}

total_collected = 0 

print("Welcome to the Cinema Booking Counter!")

while True:
    print("\nAvailable seat types:")
    for seat_type, price in ticket_prices.items():
        print(seat_type, "$",price, "-", seats_available[seat_type], "left")
    
    choice = input("\nChoose a seat type or 'exit': ")

    if choice == "exit":
        break

    if choice not in ticket_prices:
        print("That's not a valid seat type. Try again.")
        continue

    quantity = int(input("How many tickets? "))

    if quantity > seats_available[choice]:
        print("Only", seats_available[choice], choice, "seats are left.")
        continue

    total_cost = quantity * ticket_prices[choice]


    seats_available[choice] = seats_available[choice] - quantity
    
    total_collected = total_collected + total_cost

    print("Booked", quantity, choice, "tickets for 💲", total_cost)
    print("Seats left", seats_available[choice])

print("Seats remaining:")
for seat_type, seats in seats_available.items():
    print(seat_type, ":", seats)
    
print("Enough money in pocket", "Earnings are ", total_collected) 
print("💲💲 MONEY MONEY MONEY 💲💲")
