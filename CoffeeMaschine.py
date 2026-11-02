coffee_menu = {
    # Getränke mit Preis und Zutatenbedarf (dictionary)
    "1": {
        "name": "Latte Macchiato",
        "price": 5.00,
        "ingredients": {"water": 100, "coffee": 25, "oat_milk": 250}
    },
    "2": {
        "name": "Espresso",
        "price": 3.00,
        "ingredients": {"water": 50, "coffee": 20, "oat_milk": 0}
    },
    "3": {
        "name": "Cappuccino",
        "price": 4.50,
        "ingredients": {"water": 250, "coffee": 25, "oat_milk": 100}
    }
}

accepted_coins = {
    "10": 0.10,
    "20": 0.20,
    "50": 0.50,
    "1": 1.00,
    "2": 2.00
}

resources = {
    # Aktueller Füllstand der Zutaten
    "water": 2000,
    "coffee": 500,
    "oat_milk": 1000
}

resource_capacities = resources.copy()
# Maximale Füllmenge der Behälter
resource_names = {
    "water": "water tank",
    "coffee": "coffee grinder",
    "oat_milk": "oat milk tank"
}

cash_drawer = {
    # Anzahl der Münzen je Fach
    "10": 10,
    "20": 10,
    "50": 10,
    "1": 10,
    "2": 10
}


def missing_resources(ingredients):
    # Fehlt eine zutat für das gewählte Getränk?
    return [
        resource for resource, amount in ingredients.items()
        if resources[resource] < amount
    ]


def use_resources(ingredients):
    # Zutaten nach der Ausgabe abziehen
    for resource, amount in ingredients.items():
        resources[resource] -= amount


def refill_resources():
    # Alle Zutaten auf die Maximalkapazität auffüllen
    for resource, capacity in resource_capacities.items():
        resources[resource] = capacity


while True:
    # Menu
    print("\n" + "=" * 40)
    print("           COFFEE MACHINE")
    print("=" * 40)
    print("Getränke:")
    print("-" * 40)
    print(f"{'Nr.':<5}{'Getränk':<22}{'Preis':>10}")
    print("-" * 40)
    for number in coffee_menu:
        item = coffee_menu[number]
        print(f"{number:<5}{item['name']:<22}{item['price']:>7.2f} Euro")
    print("-" * 40)
    print("Befehle:")
    print("  refill  - Alle Zutaten auffüllen")
    print("  off     - Maschine ausschalten")
    print("=" * 40)

    selection = input("Bitte Getränk oder Befehl auswählen: ").lower()

    if selection == "refill":
        # Nachfüllbefehl ausführen
        refill_resources()
        print("Water tank, coffee grinder and oat milk tank refilled.")
        continue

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

    item = coffee_menu[selection]
    coffee = item["name"]
    price = item["price"]

    # Ressourcen vor der Zahlung prüfen
    missing = missing_resources(item["ingredients"])
    if missing:
        missing_names = ", ".join(resource_names[resource] for resource in missing)
        print("The selected coffee cannot be prepared.")
        print("Please refill: " + missing_names + ".")
        continue

    print("Price: " + str(price) + " Euro")
    print("Accepted coins: 10, 20, 50 Cent or 1, 2 Euro")
    print("Enter 0 to cancel.")

    money = 0
    cancelled = False
    inserted_coins = []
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
        inserted_coins.append(coin)
        print("Money inserted: " + str(round(money, 2)) + " Euro")

    if cancelled:
        continue

    if money > price:
        print("Change: " + str(round(money - price, 2)) + " Euro")

    # Eingeworfene Münzen in die Fächer legen
    for coin in inserted_coins:
        cash_drawer[coin] += 1
    # Umsatz und Ressourcen aktualisieren
    money_collected += price
    use_resources(item["ingredients"])

    print("Pouring your " + coffee + ". Enjoy!")
    print("Do you want to order another coffee? (yes/no)")
    another_order = input().lower()
    if another_order != "yes":
        print("Thank you for using the coffee machine. Coffee machine turned off.")
        # Maschine wieder einschalten
        while True:
            selection = input("Type 'on' to turn on the machine: ").lower()
            if selection == "on":
                print("Coffee machine turned on.")
                break