
einkaufsliste = []

while True:
    auswahl = int(input("Möchtest du etwas hinzufügen, entfernen, anzeigen lassen oder die App beenden? (1/2/3/4): "))
    entscheidung = "y"

    if auswahl == 1:
        while entscheidung == "y":
            einkaufsliste.append(input("Was möchtest du hinzufügen? "))
            print("Artikel hinzugefügt")
            entscheidung = input("Noch mehr hinzufügen? (y/n)")
    elif auswahl == 2:
        while entscheidung == "y":
            artikel = input("Was möchtest du entfernen? ")
            if artikel in einkaufsliste:
                einkaufsliste.remove(artikel)
                print("Artikel entfernt")
            else: print("Der Artikel ist nicht auf deiner Liste!")
            
            entscheidung = input("Noch mehr entfernen? (y/n)")
    elif auswahl == 3:
       print("Deine Einkaufsliste:", einkaufsliste)
    elif auswahl == 4:
            break