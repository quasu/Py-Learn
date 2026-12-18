# liste degistirilebilir (mutable), eleman ekleyip cikarabiliriz
sayilar = [10, 40, 20]
sayilar.append(50)
sayilar.insert(1, 15)
sayilar.sort()
print("sirali liste:", sayilar)

cikarilan = sayilar.pop()  # son elemani cikarip dondurur
print(f"cikarilan: {cikarilan}, kalan: {sayilar}")

# list comprehension: tek satirda liste uretmenin kisa yolu
kareler = [x * x for x in range(1, 6)]
cift_kareler = [x * x for x in range(1, 7) if x % 2 == 0]
print("kareler:", kareler)
print("cift kareler:", cift_kareler)

# tuple degistirilemez (immutable), sabit veriler icin kullanilir
koordinat = (41.01, 28.97)
enlem, boylam = koordinat  # unpacking (tek seferde degiskenlere dagitma)
print(f"koordinat -> enlem: {enlem}, boylam: {boylam}")
