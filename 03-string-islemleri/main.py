# stringler karakter dizisidir, indeksleme ve dilimleme (slicing) cok pratik
metin = "  python programlama notlari  "
temiz = metin.strip()  # bastaki ve sondaki bosluklari atar

print("orijinal uzunluk:", len(metin), "| temiz uzunluk:", len(temiz))
print("ilk harf:", temiz[0], "| son harf:", temiz[-1])

# dilimleme [baslangic:bitis] -> bitis indeksi dahil degil!
print("ilk 6 karakter:", temiz[0:6])
print("tersten yazilis:", temiz[::-1])

# arama ve degistirme
guncel = temiz.replace("notlari", "dersleri")
print("replace sonrasi:", guncel)
print("kelimeler:", guncel.split(" "))

# f-string ile degiskenleri yazinin icine koymak cok kolay
konu = "string"
bolum = 3
print(f"su an bolum {bolum}: {konu} islemlerindeyiz.")
