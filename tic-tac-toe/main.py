# 1. Funktion, Spielfeld erstellen

def erstelle_spielfeld():
    spielfeld = []

    for i in range(3):
        zeile = [" ", " ", " "]
        spielfeld.append(zeile)

    return spielfeld

# 2. Funktion, Spielfeld anzeigen

def drucke_Spielfeld(feld):
    for zeile in feld:
        print("|".join(zeile))
        print("------")

# 3. Funktion, zug der Spieler

def mache_zug(feld, spieler, zeile, spalte):
    if feld[zeile][spalte] ==  " ":
        feld[zeile][spalte] = spieler
        return True
    else:
        return False

# 4. Funktion, Gewinn prüfen

def gewinn_pruefen(feld, spieler):
    for zeile in range(3):    
        if feld[zeile][0] == feld[zeile][1] == feld[zeile][2] == spieler:
            return True
    for spalte in range(3):    
        if feld[0][spalte] == feld[1][spalte] == feld[2][spalte] == spieler:
            return True
    if feld[0][0] == feld[1][1] == feld[2][2] == spieler or\
        feld[0][2] == feld[1][1] == feld[2][0] == spieler:
            return True 

# 5. Funktion unentschieden

def unentschieden(feld):
    for zeile in feld:
        if " " in zeile:
            return False
    return True

# . Funktion, main

def spiele_tic_tac_toe():

    aktueller_spieler = "X"
    feld = erstelle_spielfeld()

    while True:
        drucke_Spielfeld(feld)

        zeile = int(input(f"Spieler {aktueller_spieler}, wähle deine Zeile (0-2)"))
        spalte = int(input(f"Spieler {aktueller_spieler}, wähle deine Spalte (0-2)"))

        if not mache_zug(feld, aktueller_spieler, zeile, spalte):
            print("Ungültig, bitte erneut versuchen!")
            continue
        
        if gewinn_pruefen(feld, aktueller_spieler):
            drucke_Spielfeld(feld)
            print(f"Hey, du hast gewonnen {aktueller_spieler}")
            break
        elif unentschieden(feld):
            drucke_Spielfeld(feld)
            print("Unentschieden!")
            break
        aktueller_spieler = "O" if aktueller_spieler == "X" else "X"

spiele_tic_tac_toe()