markalar = ["BMW", "Mercedes", "Audi", "Toyota"]

sonuc = len(markalar)

ilk_marka = markalar[0]
son_marka = markalar[-1]

markalar[2] = "Togg"

sonuc = markalar[:2]

markalar.append("Ford")
markalar.append("Citroen")  # append metodu tek bir eleman ekler, zincirleme kullanılamaz

del markalar[-1]  # del metodu ile listeden eleman silinir

sonuc = markalar

ogrenciler = [["Faruk", 2005, 80, 90, 50], ["Ali", 2006, 90, 80, 70], ["Ayşe", 2005, 100, 90, 80]]

ortalama = 0
not_ortalama = 0

for ogrenci in ogrenciler:
    ortalama += (2026 - ogrenci[1])

ortalama = ortalama / len(ogrenciler)

for ogrenci in ogrenciler:
    not_ortalama += (ogrenci[2] + ogrenci[3] + ogrenci[4]) / 3

not_ortalama = not_ortalama / len(ogrenciler)

print("Öğrencilerin yaş ortalaması:", ortalama)
print("Öğrencilerin not ortalaması:", not_ortalama)

print(sonuc)