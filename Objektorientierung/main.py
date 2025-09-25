# Objektorientierung

class Auto():
    
    def __init__(self, marke, modell, jahr, tueren, ps):
        self.marke = marke
        self.modell = modell
        self.jahr = jahr
        self.raeder = 4
        self.tueren = tueren
        self.ps = ps

    def details_ausgeben(self):
        print("Das Auto hat folgende Merkmale:\nMarke:",self.marke,"\nModell:", self.modell, "\nBaujahr:", self.jahr,\
              "\nAnz. Räder:", self.raeder,"\nAnz. Türen:", self.tueren, "\nPS:",self.ps)

    def begruessung(self):
        print("Hallo ich bin dein", self.marke)

    def fahren(self):
        print("BRUUUMM " * int(self.ps/100))

auto1 = Auto("Mercedes", "Amg", 2025, 2, 280)
auto2 = Auto("VW", "Golf", 2018, 4, 117)
auto3 = Auto("Lambo", "Aventador", 2025, 2, 580)

print(auto1.marke)
print(auto2.marke)
print(auto3.marke)

auto1.begruessung()
auto2.begruessung()
auto3.begruessung()

auto1.fahren()
auto2.fahren()
auto3.fahren()

class Sportwagen(Auto):
    def __init__(self, marke, modell, jahr, tueren, ps, spoiler, folierung):
        super().__init__(marke, modell, jahr, tueren, ps)
        self.spoiler = spoiler
        self.folierung = folierung
        self.auspuff = 2

sw1 = Sportwagen("Lambo", "Aventador", 2025, 2, 500, "Heckspoiler", "Keine")

class Kombi(Auto):
    def __init__(self, marke, modell, jahr, tueren, ps, ladeflaeche):
        super().__init__(marke, modell, jahr, tueren, ps)
        self.ladeflaeche = ladeflaeche

kombi1 = Kombi("Skoda", "Superb", 2025, 4, 190, 15)

kombi1.details_ausgeben()

