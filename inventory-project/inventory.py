# Voorraadfuncties

def is_bijna_op(aantal):
    return aantal >= 1 and aantal <= 4

def totaal_aantal(producten):
    totaal = 0

    for p in producten:
        totaal += p.aantal
    return totaal

def controleer_voorraad(aantal):
    if aantal < 0:
        print("Ongeldig aantal")
    elif aantal == 0:
        print("Uitverkocht")
    elif is_bijna_op(aantal):
        print("Bijna op")
    else:
        print("Op voorraad")

def toon_producten(producten):
    print("Producten tonen")
    for p in producten:
        print(p.beschrijving())
    print("Totaal:", totaal_aantal(producten))

def vraag_productnaam():
    while True:
        product = input("Wat is het product? ").strip()
        if product == "":
            print("Productnaam mag niet leeg zijn.")
            continue
        elif product.isdigit():
            print("Voer een geldig product in")
            continue
        return product

def vraag_aantal():
    while True:
        try:
            aantal = int(input("Hoeveel producten? "))
            if aantal < 0:
                print("Aantal mag niet negatief zijn.")
                continue
            return aantal
        except ValueError:
            print("Voer een geheel getal in.")

def vraag_prijs():
    while True:
        try:
            prijs = float(input("Wat is de prijs per stuk? "))
            if prijs <0:
                print("Prijs mag niet negatief zijn.")
                continue
            return prijs
        except ValueError:
            print("Voer een geldige prijs in.")

def voeg_product_toe(producten):
    naam = vraag_productnaam()
    aantal = vraag_aantal()
    prijs = vraag_prijs()
    maak_product(producten, naam, aantal, prijs)

    print(f"{naam} is toegevoegd.")

def maak_product(producten, naam, aantal, prijs):
    nieuw_product = Product(naam, aantal, prijs)

    producten.append(nieuw_product)

#Producten

class Product:
    def __init__(self, naam, aantal, prijs):
        self.naam = naam
        self.aantal = aantal
        self.prijs = prijs

    def beschrijving(self):
        return f"{self.naam}: {self.aantal} stuks. Prijs: €{self.prijs:.2f}"

    def voeg_voorraad_toe(self, toevoeging):
        if toevoeging <= 0:
            print(f"Ongeldig aantal voor toevoeging. Voorraad is {self.aantal}.")
        else:
            self.aantal += toevoeging
            print(f"{toevoeging} stuks toegevoegd. Voorraad is nu {self.aantal}.")