producten = [{"naam": "Appels", "aantal": 7, "prijs": 0.75}]
producten.append({"naam": "Bananen", "aantal": 5, "prijs": 0.90})
producten.append({"naam": "Peren", "aantal": 3, "prijs": 1.20})
producten.append({"naam": "Avocado's", "aantal": 12, "prijs": 2.50})
producten.append({"naam": "Druiven", "aantal": 26, "prijs": 0.30})

aantal = int(input("Hoeveel producten? "))
product = input("Wat is het product? ").strip()
print(f"Je hebt {aantal} {product}.")

aantal = int (input("Aantal: "))
if aantal < 0:
    print("Ongeldig aantal")
elif aantal == 0:
    print("Uitverkocht")
elif aantal < 5:
    print("Bijna op")
else:
    print("Op voorraad")

while True:
    keuze = input("Wat wilt u doen? ")
    if keuze == "0":
        break
    elif keuze == "1":
        print("Producten tonen")
        for p in producten:
            print(p["naam"], p["aantal"])
        print("Totaal:", sum(p["aantal"] for p in producten))
    elif keuze == "2":
        print("Product toevoegen")