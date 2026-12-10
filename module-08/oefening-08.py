fruit = [{"naam": "Appel", "aantal": 13}]
fruit.append({"naam": "Peer", "aantal": 7})
fruit.append({"naam": "Banaan", "aantal": 3})
fruit.append({"naam": "Kiwi", "aantal": 16})
for x in fruit:
    print(x["naam"], x["aantal"])
print("Totaal:",  sum(x["aantal"] for x in fruit))