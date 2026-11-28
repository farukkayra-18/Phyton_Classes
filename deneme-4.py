ogrenciler = {
    101 : {"ad": "Faruk", "dogum_yili": 2005, "notlar": [80, 90, 50]},
    102 : {"ad": "Ali", "dogum_yili": 2006, "notlar": [90, 80, 70]},
    103 : {"ad": "Ayşe", "dogum_yili": 2005, "notlar": [100, 90, 80]}
}

mesaj = f"101 numaralı {ogrenciler[101]['ad']}'nin yaşı {2026 - ogrenciler[101]['dogum_yili']} dır ve not ortalaması {(sum(ogrenciler[101]['notlar']) / len(ogrenciler[101]['notlar']))} dır."

print(mesaj)
