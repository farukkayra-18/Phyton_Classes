yemekTarifi = {
    "tarif": "Makarna",
    "görsel" : "https://example.com/makarna.jpg",
    "amaç": "Lezzetli ve kolay bir makarna tarifi",
}

sonuc = yemekTarifi["tarif"] # dictionary içerisindeki keye ulaşmak için kullanılır
sonuc = yemekTarifi.get("görsel") # get metodu ile keye ulaşılır, eğer key yoksa hata vermez ve None döndürür
sonuc = yemekTarifi.keys() # keyleri listeler halinde döndürür
sonuc = yemekTarifi.values() # valueleri listeler halinde döndürür
sonuc = yemekTarifi.items() # listeler halinde döndürür

sonuc = yemekTarifi.update({"tarif": "Spagetti"}) # update metodu ile keyin value değeri değiştirilir
sonuc = yemekTarifi.pop("amaç") # pop metodu ile key ve value silinir ve value değeri döndürülür
sonuc = yemekTarifi.clear() # clear metodu ile dictionary içerisindeki tüm key ve value silinir
sonuc = yemekTarifi.copy() # copy metodu ile dictionary kopyalanır
sonuc = yemekTarifi.popitem() # popitem metodu ile son eklenen key ve value silinir ve tuple olarak döndürülür


print(sonuc)