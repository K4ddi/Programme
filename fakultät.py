print ("gib eine zahl ein")
n = int ( input ())
fakultaet = 1 

for i in range (1, n + 1):
    fakultaet *= i

print (fakultaet)