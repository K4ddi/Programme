coffee_menu = {
    "1": ["Latte", 5.00],
    "2": ["Espresso", 3.00],
    "3": ["Cappuccino", 4.50]
}

accepted_coins = {
    "10": 0.10,
    "20": 0.20,
    "50": 0.50,
    "1": 1.00,
    "2": 2.00
}

while True:
    print("\nCoffee Machine")
    for number in coffee_menu:
        print(number + ": " + coffee_menu[number][0] + " - "
              + str(coffee_menu[number][1]) + " Euro")
    print("off: Turn off the machine")

    selection = input("Please select an item: ").lower()

    if selection == "off":
        print("Coffee machine turned off.")
        while True:
            selection = input("Type 'on' to turn on the machine: ").lower()
            if selection == "on":
                print("Coffee machine turned on.")
                break
        continue

    if selection not in coffee_menu:
        print("Invalid selection.")
        continue

    coffee = coffee_menu[selection][0]
    price = coffee_menu[selection][1]
    print("Price: " + str(price) + " Euro")
    print("Accepted coins: 10, 20, 50 Cent or 1, 2 Euro")
    print("Enter 0 to cancel.")

    money = 0
    cancelled = False
    while money < price:
        coin = input("Insert a coin: ").lower()

        if coin == "0":
            print("Order cancelled.")
            print("Refund: " + str(round(money, 2)) + " Euro")
            cancelled = True
            break

        if coin not in accepted_coins:
            print("This coin is not accepted.")
            continue

        money += accepted_coins[coin]
        print("Money inserted: " + str(round(money, 2)) + " Euro")

    if cancelled:
        continue

    if money > price:
        print("Change: " + str(round(money - price, 2)) + " Euro")

    print("Pouring your " + coffee + ". Enjoy!")