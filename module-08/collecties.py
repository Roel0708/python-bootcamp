producten = [{"naam": "Pen", "aantal": 8}]
producten.append({"naam": "Schrift", "aantal": 3})
producten.append({"naam": "Agenda", "aantal": 14})
producten.append({"naam": "Potlood", "aantal": 7})
producten.append({"naam": "Post-it", "aantal": 5})
producten.append({"naam": "Gum", "aantal": 10})
for p in producten:
    print(p["naam"], p["aantal"])
print("Totaal:", sum(x["aantal"] for x in producten))
