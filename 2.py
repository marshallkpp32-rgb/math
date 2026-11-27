kursi = ["Barry", "Karrie", "Son", "Jerry", "Garry"]
kursi.append("Drax")
kursi[kursi.index("Son")] = "Ace"
print("Allen" in kursi) 
kursi = sorted(kursi)
print(kursi)  
for nama in kursi:
    print(nama)
kursi.clear()
print(kursi)  