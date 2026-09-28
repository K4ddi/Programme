Coffee_Menu = { 
    "Espresso" : "3.00",
    "Latte" : "5.00",
    "Cappuccino" : "4.50"}

while(1):
    print("Welcome to the Coffee Machine! \n")

    i = 1
    for item in Coffee_Menu:
        print(str(i)+ ". " + item + ": " + Coffee_Menu[item] + "€")
        i+= 1

    money = 0
    while True:
        scan = int(input("Please Select an Item: "))
        if(scan < 1 or scan >= len(Coffee_Menu)):
            print("Invalid Selection")
        else:
            break
        
    if(scan == 1):
        print("You have selected Espresso. Please pay 3.00€")
        money = 3.00
    elif(scan == 2):
        print("You have selected Latte. Please pay 5.00€")
        money = 5.00
    elif(scan == 3):
        print("You have selected Cappuccino. Please pay 4.50€")
        money = 4.50

    while True:
        scan2 = input("Please insert the correct amount of money: ")
        if(float(scan2) >= money):
            print("Thank you for your payment. Your coffee is being prepared.")
            break
        elif(float(scan2) < money):
            print("Insufficient funds. Please insert the correct amount.")


    print("Do you want another coffee? (y/n)")
    scan3 = input("y/n: ")
    if(scan3 == "y"):
        continue
    elif(scan3 == "n"):
        print("Thank you for using the Coffee Machine. Have a great day!")
        break