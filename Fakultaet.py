"""
n = int(input('N: '))
fakultaet = 1

for i in range(1, n + 1):
    fakultaet *= i

print("Die Fakultaet von", n, "ist", fakultaet)
"""

def fakultaetFunc(n):
    if n <= 1:
        return 1
    return n * fakultaetFunc(n - 1)


n = int(input('N: '))
print(f'Fakultät von {n} ist: {fakultaetFunc(n)}')