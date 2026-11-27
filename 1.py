nilai = {"Mady": 8, "Roger": 5, "Paul": 5, "Lucy": 7}
susulan = {"Ken": 8, "Andrea": 7, "Smith": 6}
nilai.update(susulan)
for nama in ["Roger", "Paul", "Smith"]:
    nilai[nama] = 8
for nama, n in nilai.items():
    if n >= 8:
        print(nama, n)