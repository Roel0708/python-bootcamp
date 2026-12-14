# Functies

def is_bijna_op(aantal):
    if aantal >= 1 and aantal <= 4:
        return True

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

def toon_menu():
    print("0. Afsluiten")
    print("1. Producten tonen")
    print("2. Product toevoegen")

def toon_producten(producten):
    print("Producten tonen")
    for p in producten:
        print(p["naam"], p["aantal"])
    print("Totaal:", totaal_aantal(producten))

def voeg_product_toe(producten):
    naam = input("Naam van het product: ").strip()
    aantal = int(input("Aantal: "))
    prijs = float(input("Prijs per stuk: "))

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

# User input

aantal = int(input("Hoeveel producten? "))
product = input("Wat is het product? ").strip()
print(f"Je hebt {aantal} {product}.")

aantal = int(input("Aantal: "))
controleer_voorraad(aantal)

# Hoofdmenu

while True:
    toon_menu()
    keuze = input("Wat wilt u doen? ")
    
    if keuze == "0":
        break
    elif keuze == "1":
        toon_producten(producten)
    elif keuze == "2":
        voeg_product_toe(producten)
    else:
        print("Ongeldige keuze")