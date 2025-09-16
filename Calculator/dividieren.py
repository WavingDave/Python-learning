def dividieren(zahl1, zahl2):
    if zahl1 > zahl2:
        return zahl1 / zahl2
    elif zahl1 == 0 or zahl2 == 0:
        print("Fehler, Division durch 0")
        return None
    else:
        return zahl2 / zahl1