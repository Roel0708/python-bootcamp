from inventory import (
    toon_producten,
    voeg_product_toe,
    vraag_aantal,
    vraag_productnaam,
)
from storage import bewaar_producten, laad_producten

# Menufunctie

def toon_menu():
    print("0. Afsluiten")
    print("1. Producten tonen")
    print("2. Product toevoegen")

# Functieaanroepen
aantal = vraag_aantal()
product = vraag_productnaam()

print(f"Je hebt {aantal} {product}.")

# Hoofdmenu
producten = laad_producten()

while True:
    toon_menu()
    keuze = input("Wat wilt u doen? ")
    
    if keuze == "0":
        break
    elif keuze == "1":
        toon_producten(producten)
    elif keuze == "2":
        voeg_product_toe(producten)
        bewaar_producten(producten)
    else:
        print("Ongeldige keuze")