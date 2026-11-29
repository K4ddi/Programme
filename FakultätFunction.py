def fakultaet(n):
    fakultaet = 1
    for i in range(1, n + 1):
        fakultaet *= i
    return fakultaet

n = int(input("Gibt eine Zahl ein: "))
print(fakultaet(n))