nutellaG = 700
nutellaP = 8.27
nutokaG = 550
nutokaP = 7.9
PreisNutella = nutellaP / nutellaG
PreisNutoka = nutokaP / nutokaG

if(PreisNutoka > PreisNutella):
    print("Nutella BILLIG")
else:
    print("Nutoka BILLIG")