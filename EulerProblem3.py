max_prime = -1
n = int(input('Enter a number:  '))
 #1 
print("Teiler: 2")
while n % 2 == 0:
    max_prime = 2
    n /= 2
    print("N:" , n)

#2
i = 3
while i * i <= n:
    print("Teiler:" ,i)
    while n % i == 0:
        max_prime = i
        n /= i
    print("N:" , n)
    print(n, " kann nicht mehr durch ", i, " geteilt werden")
    i += 2

#3
if(n > 2):
    print(n, " ist größer als 2")
    max_prime = n


print("Prime: ",max_prime)
