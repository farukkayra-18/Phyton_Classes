ogrenciler = {
    101 : {"ad": "Faruk", "dogum_yili": 2005, "notlar": [80, 90, 50]},
    102 : {"ad": "Ali", "dogum_yili": 2006, "notlar": [90, 80, 70]},
    103 : {"ad": "Ayşe", "dogum_yili": 2005, "notlar": [100, 90, 80]}
}
number = int(input("Öğrenci numarasını giriniz: "))
ogrenci = ogrenciler[number]

mesaj = f"{number} numaralı {ogrenci['ad']}'nin yaşı {2026 - ogrenci['dogum_yili']} dir ve not ortalaması {(sum(ogrenci['notlar']) / len(ogrenci['notlar']))} dır."

print(mesaj)
