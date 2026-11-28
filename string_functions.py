mesaj = "btk akademi, python kursu"

# sonuc = mesaj.upper() hepsi büyük harf yapar
# sonuc = mesaj.lower() hepsi küçük harf yapar
# sonuc = mesaj.title() kelimelerin ilk harf büyük
# sonuc = mesaj.capitalize() sadece ilk harf büyük
# sonuc = mesaj.isupper() hepsi büyük harf mi
# sonuc = mesaj.islower() hepsi küçük harf mi
# sonuc = mesaj.split() boşluklardan ayırır
# sonuc = mesaj.split(",") virgülden ayırır
# sonuc = mesaj.strip() baştaki ve sondaki boşlukları siler
# sonuc = mesaj.index("python") hangi indexte olduğunu verir
# sonuc = mesaj.startswith("btk") btk ile başlıyor mu
# sonuc = mesaj.endswith("kursu") kursu ile bitiyor mu
# sonuc = mesaj.replace("python", "java")  # kelimeyi değiştirir

kursAdi = "Btk Akademi Python İle Programlamaya Giriş Dersleri"
kursAdresi = "https://www.btkakademi.gov.tr/"

# sonuc = kursAdresi.count(".")
# sonuc = kursAdi.find("Python")  # kelimenin indexini verir
sonuc = kursAdi.isalpha()  # sadece harflerden oluşuyor mu

print(sonuc)