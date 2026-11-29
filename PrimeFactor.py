n = 600851475143
faktor = 2
groesster_faktor = 1

while faktor * faktor <= n:
    if n % faktor == 0:
        groesster_faktor = faktor
        n = n // faktor
    else:
        faktor += 1

if n > 1:
    groesster_faktor = n

print("Der größte Primfaktor ist:", groesster_faktor)