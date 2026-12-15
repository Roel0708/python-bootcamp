import json
import sys

def laad_producten():
    try: 
        with open("producten.json", "r", encoding="utf-8") as bestand:
            producten = json.load(bestand)

    except FileNotFoundError:
        producten = []
        print("Geen opgeslagen gegevens gevonden.")

    except json.JSONDecodeError:
        print("Het bestand is beschadigd. De gegevens zijn niet gewijzigd en het programma wordt afgesloten.")
        sys.exit(1)
    
    return producten

def bewaar_producten(producten):
    with open("producten.json", "w", encoding="utf-8") as bestand:
        json.dump(producten, bestand, indent=2, ensure_ascii=False)
