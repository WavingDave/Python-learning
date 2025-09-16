from addieren import addieren
from subtrahieren import subtrahieren
from multiplizieren import multiplizieren
from dividieren import dividieren

zahl1 = int(input("Bitte erste Zahl eingeben:" ))
zahl2 = int(input("Bitte zweite Zahl eingeben:" ))
auswahl = (input("Bitte Rechenart auswählen: + , - , * , / :"))

match (auswahl):
    case "+":
        ergebnis = addieren(zahl1, zahl2)
    case "-":
        ergebnis = subtrahieren(zahl1, zahl2)
    case "*":
        ergebnis = multiplizieren(zahl1, zahl2)
    case "/":
        ergebnis = dividieren(zahl1, zahl2)
    

print("Das egrebnis von ", zahl1, auswahl, zahl2, "ist: ", ergebnis)