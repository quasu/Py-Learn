# burda range son sayiyi dahil etmiyo, yani range(1, 6) 1'den 5'e kadar gider
print("for + range(1, 6):", end=" ")
for i in range(1, 6):
    print(i, end=" ")
print()

# liste gezerken hem sirasini hem elemanini almak icin enumerate cok iyi
renkler = ["kirmizi", "mavi", "yesil"]
for sira, renk in enumerate(renkler, start=1):
    print(f"{sira}. renk: {renk}")

# while dongusu
sayac = 3
print("geri sayim:", end=" ")
while sayac > 0:
    print(sayac, end=" ")
    sayac -= 1
print()

# continue ve break ornegi
print("tek sayilar (7de dur):", end=" ")
for sayi in range(1, 15):
    if sayi % 2 == 0:
        continue
    if sayi == 9:
        break
    print(sayi, end=" ")
print()
