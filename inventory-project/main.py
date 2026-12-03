product = "appels"
aantal = 7
prijs = 0.75

product = "bananen"
aantal = 5
prijs = 0.90

product = "peren"
aantal = 3
prijs = 1.20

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
        print("producten tonen")
    elif keuze == "2":
        print("product toevoegen")