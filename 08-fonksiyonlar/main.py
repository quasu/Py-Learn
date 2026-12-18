# varsayilan parametreli fonksiyon
def selamla(isim="misafir"):
    print(f"merhaba {isim}!")


# python'da bir fonksiyondan birden fazla deger dondurebiliyoruz (tuple doner)
def istatistik(sayilar):
    return min(sayilar), max(sayilar), sum(sayilar) / len(sayilar)


# *args kac tane pozisyonel arguman gelirse hepsini tuple olarak alir
def hepsini_topla(*sayilar):
    return sum(sayilar)


# **kwargs isim=deger seklindeki argumanlari sozluk olarak toplar
def profil_yazdir(ad, **ekstra):
    print(f"ad: {ad}")
    for k, v in ekstra.items():
        print(f"  {k}: {v}")


selamla()
selamla("kerem")

en_az, en_cok, ort = istatistik([10, 25, 40, 15])
print(f"min: {en_az}, max: {en_cok}, ort: {ort}")

print("args toplami:", hepsini_topla(3, 5, 7, 10))
profil_yazdir("ayse", sehir="izmir", sinif=2)

# lambda tek satirlik isimsiz kucuk fonksiyon yazmak icin
kare = lambda x: x * x
print("lambda kare(6):", kare(6))
