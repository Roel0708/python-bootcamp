# Voorraadfuncties

def is_bijna_op(aantal):
    if aantal >= 1 and aantal <= 4:
        return True
    else:
        return False

def totaal_aantal(producten):
    totaal = 0

    for p in producten:
        totaal += p["aantal"]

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
        print(p["naam"], p["aantal"])
    print("Totaal:", totaal_aantal(producten))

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

    producten.append({
        "naam": naam,
        "aantal": aantal,
        "prijs": prijs
    })

    print(f"{naam} is toegevoegd.")

# Productenlijst

producten = [
    {"naam": "Appels", "aantal": 7, "prijs": 0.75},
    {"naam": "Bananen", "aantal": 5, "prijs": 0.90},
    {"naam": "Peren", "aantal": 3, "prijs": 1.20},
    {"naam": "Perziken", "aantal": 12, "prijs": 2.40},
    {"naam": "Druiven", "aantal": 31, "prijs": 0.30}
]    
