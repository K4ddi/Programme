def fakultaet(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * fakultaet(n - 1)

n = int(input("Gib eine Zahl ein: "))
print(fakultaet(n))