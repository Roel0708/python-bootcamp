class Product:
    def __init__(self, naam, aantal):
        self.naam = naam
        self.aantal = aantal

    def beschrijving(self):
        return f"{self.naam}: {self.aantal} stuks"

    def voeg_voorraad_toe(self, toevoeging):
        if toevoeging <= 0:
            print(f"Ongeldig aantal voor toevoeging. Voorraad is {self.aantal}.")
        else:
            self.aantal += toevoeging
            print(f"{toevoeging} stuks toegevoegd. Voorraad is nu {self.aantal}.")

        
pen = Product("Pen", 5)
print(pen.beschrijving())

appel = Product("Appel", 13)
print(appel.beschrijving())

fiets = Product("Fiets", 7)
print(fiets.beschrijving())
