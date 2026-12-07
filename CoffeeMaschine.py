import csv
from datetime import datetime
from pathlib import Path
import signal
import sys

coffee_menu = {
    # Getränke und Zutaten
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
    # Aktueller Bestand
    "water": 2000,
    "coffee": 500,
    "oat_milk": 1000
}
resource_capacities = resources.copy()

# Maximale Mengen
resource_names = {
    "water": "water tank",
    "coffee": "coffee grinder",
    "oat_milk": "oat milk tank"
}

cash_drawer = {
    # Münzen im Fach
    "10": 10,
    "20": 10,
    "50": 10,
    "1": 10,
    "2": 10
}
money_collected = 0.00
report_file = "report.txt"
replenishment_log = "replenishment.log"
state_file = Path("report.csv")


def load_state():
    legacy_cash_total = False
    try:
        with state_file.open("r", newline="", encoding="utf-8-sig") as state:
            for row in csv.reader(state, delimiter=";"):
                if len(row) != 2:
                    raise ValueError(f"Invalid row in {state_file}: {row}.")

                name, amount = row
                name = name.strip().lower().replace(" ", "_")
                if name == "cash_drawer":
                    legacy_cash_total = True
                    continue

                amount = int(amount)
                if name.startswith("cash_") and name[5:] in cash_drawer:
                    if amount < 0:
                        raise ValueError("Coin counts cannot be negative.")
                    cash_drawer[name[5:]] = amount
                elif name in resources:
                    if not 0 <= amount <= resource_capacities[name]:
                        raise ValueError(f"Invalid amount for {name}: {amount}.")
                    resources[name] = amount
                else:
                    raise ValueError(f"Unknown state value: {name}.")
    except FileNotFoundError:
        print("No state file found. Using default values.")
        return

    if legacy_cash_total:
        print("Legacy cash total found; using default coin counts.")
    print(f"Loaded resources: {resources}")
    print(f"Loaded cash drawer: {cash_drawer}")


def save_state():
    with state_file.open("w", newline="", encoding="utf-8") as state:
        writer = csv.writer(state, delimiter=";")
        writer.writerows(
            (name, amount) for name, amount in resources.items()
        )
        writer.writerows(
            (f"cash_{denomination}", count)
            for denomination, count in cash_drawer.items()
        )
    print(f"Machine state saved to {state_file}.")


def missing_resources(ingredients):
    # Fehlende Zutaten prüfen
    return [
        resource for resource, amount in ingredients.items()
        if resources[resource] < amount
    ]


def use_resources(ingredients):
    # Zutaten abziehen
    for resource, amount in ingredients.items():
        resources[resource] -= amount


def refill_resources():
    # Zutaten auffüllen
    for resource, capacity in resource_capacities.items():
        resources[resource] = capacity


def create_report():
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    # Report speichern
    report_lines = [
        timestamp,
        "Coffee Machine Report",
        "====================",
        f"Water: {resources['water']} ml",
        f"Coffee: {resources['coffee']} g",
        f"Oat milk: {resources['oat_milk']} ml",
        f"Money collected: {money_collected:.2f} Euro \n"
    ]
    report = "\n".join(report_lines)

    print("\n" + report)
    with open(report_file, "a", encoding="utf-8") as file:
        file.write(report + "\n")


def log_replenishment():
    # Nachfüllen protokollieren
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(replenishment_log, "a", encoding="utf-8") as file:
        file.write(f"{timestamp} - Resources replenished\n")


def clear_screen():
    # Bildschirm leeren
    print("\033[2J\033[H", end="")


def wait_for_continue():
    # Ausgabe anzeigen
    input("\nEnter drücken, um fortzufahren...")


def stop_machine(signal_number, frame):
    # Strg+C abfangen
    print("\nCoffee machine stopped.")
    sys.exit(0)


def show_menu():
    # Menü anzeigen
    clear_screen()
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
    print("  report     - Füllstände und Umsatz anzeigen")
    print("  replenish  - Alle Zutaten auffüllen")
    print("  off        - Maschine ausschalten")
    print("=" * 40)


def replenish():
    # Zutaten auffüllen
    refill_resources()
    log_replenishment()
    print("Water tank, coffee grinder and oat milk tank replenished.")


def take_payment(price):
    print("Price: " + str(price) + " Euro")
    print("Accepted coins: 10, 20, 50 Cent or 1, 2 Euro")
    print("Enter 0 to cancel.")

    money = 0
    inserted_coins = []
    while money < price:
        coin = input("Insert a coin: ").lower()

        if coin == "0":
            print("Order cancelled.")
            print("Refund: " + str(round(money, 2)) + " Euro")
            return None

        if coin not in accepted_coins:
            print("This coin is not accepted.")
            continue

        money += accepted_coins[coin]
        inserted_coins.append(coin)
        print("Money inserted: " + str(round(money, 2)) + " Euro")

    if money > price:
        print("Change: " + str(round(money - price, 2)) + " Euro")

    for coin in inserted_coins:
        cash_drawer[coin] += 1
    return money


def serve_coffee(item):
    global money_collected

    price = item["price"]
    payment = take_payment(price)
    if payment is None:
        return

    # Umsatz und Bestand aktualisieren
    money_collected += price
    use_resources(item["ingredients"])

    print("Pouring your " + item["name"] + ". Enjoy!")
    print("Do you want to order another coffee? (yes/no)")
    return input().lower() == "yes"


def turn_machine_on():
    print("Thank you for using the coffee machine. Coffee machine turned off.")
    while input("Type 'on' to turn on the machine: ").lower() != "on":
        pass
    print("Coffee machine turned on.")


load_state()
signal.signal(signal.SIGINT, stop_machine)

while True:
    show_menu()
    selection = input("Auswahl: ").lower()

    if selection == "report":
        create_report()
    elif selection in ("replenish", "refill"):
        replenish()
    elif selection == "off":
        save_state()
        print("Coffee machine turned off.")
        turn_machine_on()
        continue
    elif selection not in coffee_menu:
        print("Invalid selection.")
    else:
        item = coffee_menu[selection]
        missing = missing_resources(item["ingredients"])
        if missing:
            missing_names = ", ".join(resource_names[resource] for resource in missing)
            print("The selected coffee cannot be prepared.")
            print("Please refill: " + missing_names + ".")
        else:
            order_again = serve_coffee(item)
            if order_again is None:
                wait_for_continue()
            elif not order_again:
                turn_machine_on()
            continue

    wait_for_continue()