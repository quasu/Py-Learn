# python'da degiskenin tipini bastan yazmiyoruz, atadigin degere gore kendisi anliyor
yas = 20
ortalama = 3.42
isim = "deniz"
aktif_mi = True

print("yas:", yas, "-> tipi:", type(yas))
print("ortalama:", ortalama, "-> tipi:", type(ortalama))
print("isim:", isim, "-> tipi:", type(isim))
print("aktif_mi:", aktif_mi, "-> tipi:", type(aktif_mi))

# kullanicidan gelen seyler genelde string oluyo, islem yapmak icin cevirmek lazim
metin_sayi = "45"
toplam = int(metin_sayi) + 15
print("donusturulmus toplam:", toplam)

# int() ondaligi yuvarlamaz, direkt keser
print("int(3.99):", int(3.99))
print("float(7):", float(7))
print("bool(0):", bool(0), "| bool('a'):", bool("a"))
