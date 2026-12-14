def vraag_aantal():
    while True:
        try:
            aantal = int(input("Aantal: "))
            if aantal < 0:
                print("Aantal mag niet negatief zijn.")
                continue
            return aantal
        except ValueError:
            print("Voer een geheel getal in.")

aantal = vraag_aantal()
print(aantal)

def vraag_productnaam():
    while True:
        naam = input("Productnaam: ")
        if naam == "":
                print("Productnaam mag niet leeg zijn.")
                continue
        return naam