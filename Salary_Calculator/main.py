go_again = "y"

while go_again != "n":

    monatsgehalt = int(input("Monatliches Bruttoeinkommen eingeben: "))
    arbeitszeit_pro_woche = int(input("Arbeitszeit pro Woche in Stunde eingeben: "))

    jahresgehalt = monatsgehalt * 12
    arbeitszeit_pro_jahr = arbeitszeit_pro_woche * 52
    stundenlohn = jahresgehalt / arbeitszeit_pro_jahr

    print("Dein Jahresbruttoeinkommen beträgt: " + str(jahresgehalt) + " €")
    print("Dein Stundenlohn beträgt: " + str(round(stundenlohn, 2)) + " €")

    go_again = input("Möchtest du ein anderes Gehalt berechnen? (y/n): ")

