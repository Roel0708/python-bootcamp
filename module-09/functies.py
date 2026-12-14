def bereken_totaal(aantal, prijs):
    return aantal * prijs

def is_bijna_op(aantal):
    if aantal >= 1 and aantal <= 4:
        return True
    else:
        return False

uitkomst = bereken_totaal(3, 2.5)
print(uitkomst)

def totaal_aantal(producten):
    totaal = 0

    for product in producten:
        totaal += product["aantal"]
    return totaal

voorraad = [
    {"naam": "Appels", "aantal": 5},
    {"naam": "Bananen", "aantal": 7},
    {"naam": "Druiven", "aantal": 13}
]

print(totaal_aantal(voorraad))



