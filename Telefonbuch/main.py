
telefonbuch = {
    "Kevin": "015730114365"
}
weiter = True

while weiter == True:

    auswahl = int(input("Möchtest du suchen, hinzufügen, löschen, anzeigen oder beenden? (1/2/3/4/5)" ))

    if auswahl == 1: 
        suche = input("Nach wem suchst du? ")
        if suche in telefonbuch:
            print(suche, "Telefonnummer lautet:", telefonbuch[suche])
        else:
            print("Kein Eintrag gefunden")
    elif auswahl == 2:
        name = input("Bitte den Namen Eintragen ")
        nummer = input("Bitte die Telefonnummer hinzufügen ")
        telefonbuch[name] = nummer
        print(name, "wurd mit folgender Nummer hinzugefügt:", nummer, "\n")
    elif auswahl == 3:
        löschen = input("Welchen Eintrag möchtest du löschen?")
        del telefonbuch[löschen]
        print(löschen, "wurd egelöscht\n")
    elif auswahl == 4:
        for name, nummer in telefonbuch.items():
            print(name, ":",nummer,"\n")
    elif auswahl == 5:
        beenden = input("Möchtest du das Programm wirklich beenden? (j/n)")
        if beenden == "j":
            weiter = False
        else: 
            weiter = True
