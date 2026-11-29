x = "Hallo"

x = "H" + x[1:]
#Aufgabe: Hallo zehn mal so effizient wie möglich ausgeben
print (((x) + " " )* 10)
#funktionen für strings
#alles groß schreiben - die funktion schreibt jeden buchstaben aus dem string groß 
y = "Hallo Aaliyah, ich lerne Python."
print(y.upper())
#alles klein schreiben
print(y.lower())
#string aufteilen, an jedem wort oder nach belieben in den klammern schreiben 
print (y.split(","))
#find gibt den index wo sich das gesuchte wort befindet bzw. wo es anfängt 
a = "Ich hasse Programmieren :("
print (a [a.find("Programmieren"):])