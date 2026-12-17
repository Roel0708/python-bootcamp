import json
import sys

from inventory import Product


def laad_producten():
    try: 
        with open("producten.json", "r", encoding="utf-8") as bestand:
            producten_data = json.load(bestand)

    except FileNotFoundError:
        producten_data = []
        print("Geen opgeslagen gegevens gevonden.")

    except json.JSONDecodeError:
        print("Het bestand is beschadigd. De gegevens zijn niet gewijzigd en het programma wordt afgesloten.")
        sys.exit(1)

    producten = []

    for p in producten_data:
        nieuw_product = Product(
            p["naam"],
            p["aantal"],
            p["prijs"]
        )
        producten.append(nieuw_product)
    return producten

def bewaar_producten(producten):
    producten_data = []

    for p in producten:
        producten_data.append({
            "naam": p.naam,
            "aantal": p.aantal,
            "prijs": p.prijs
            })

    with open("producten.json", "w", encoding="utf-8") as bestand:
        json.dump(producten_data, bestand, indent=2, ensure_ascii=False)
