# Strings

""" x = "Hallo mein Name ist David, ich übe aktuell Python"
y = "hallo"


print("Die Variable X hat",len(x), "Zeichen")

y = "h"

print(y)

index = x.find(y)

print(index) """

# Bools

""" alter = int(input("Wie alt bist du? "))
anzahl = int(input("Wie viele Tickets möchtest du kaufen? "))

if alter >= 65:
    print("Dein Pries ist:", 7.5 * anzahl)
elif alter >= 18:
    print("Dein Pries ist:", 10 * anzahl)
else:
    print("Dein Pries ist:", 5 * anzahl) """


# Listen
""" emptyList = []
shoppingList = [
    2, "Bananen",
    2, "Tomaten",
    3, "Äpfel",
    1, "Brot",
    2, "Aufschnitt"
]

shoppingList.append("Nüsse")
shoppingList.insert(2, "5")
shoppingList.insert(3,"Schokolade")

for item in shoppingList:
    print(item)
    del shoppingList[item]        


shoppingList.remove("Brot")
print(shoppingList) """

# for Schleifen

""" liste = ["Ban", "Erd", "Nuss", "Trau"]

wohnungen = [1500, 1000, 800, 9000, 400]
bezahlbar = []

for i in wohnungen:
    if i <=1000:
        bezahlbar.append(i)
    else:
        print(i,"Ist zu teuer!" )
print(bezahlbar) """

# Dictionary (dict) 

""" leeres_dict = {}

einkaufs_dict = {
    "Artikelname": "Banane", 
    "Pries":        2,
    "Ablaufdatum":  2024,
    "Marke":        ["Chiquita", "Fairtrade", "Bio"]
}

print(einkaufs_dict["Marke"] ) """

# Funktionen
""" 
name = "Dave"

def begruessung(name):
    print("Herzliche Willkommen", name)

begruessung(name) """

# Exceptions

try:
    ergebnis = 10/0
except ZeroDivisionError:
    print("Dividieren durch 0 nicht möglich")
