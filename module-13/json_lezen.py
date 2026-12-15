import json
import sys

try: 
    with open("producten.json", "r", encoding="utf-8") as bestand:
        producten = json.load(bestand)

except FileNotFoundError:
    producten = []
    print("Geen opgeslagen gegevens gevonden.")

except json.JSONDecodeError:
    print("Het bestand is beschadigd. De gegevens zijn niet gewijzigd en het programma wordt afgesloten.")
    sys.exit(1)

for p in producten:
    print(p["naam"], ":",  p["aantal"])
