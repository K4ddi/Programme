zahl1 = int(input("Erste Zahl eingeben: "))
zahl2 = int(input("Zweite Zahl eingeben: "))

while zahl2 != 0:
    rest = zahl1 % zahl2
    zahl1 = zahl2
    zahl2 = rest

print("Der größte gemeinsame Teiler ist:", zahl1)
