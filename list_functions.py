sayilar = [1, 2, 3, 4, 5]
isimler = ["Ali", "Ayşe", "Mehmet", "Canan"]

# ekleme
sayilar.append(12)
isimler.append("Çınar")

sayilar.insert(0, 100)
sayilar.insert(-1, 100)
sayilar.insert(-3, 100)
sayilar.insert(len(sayilar), 100)

# silme
sayilar.pop()
sayilar.pop(0)
isimler.remove("Canan")

# sıralama
sayilar.sort()
isimler.sort()
sayilar.reverse()

# arama
sonuc = sayilar.index(4)
sonuc = sayilar.count(4)
sonuc = isimler.count("Canan")

print(sonuc)



