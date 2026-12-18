class Kitap:
    # sinif degiskeni: tum kitap nesneleri icin ortak
    kutuphane_adi = "merkez kutuphane"

    # __init__ kurucu metod, nesne olusturulunca otomatik calisir
    # self ise o an olusturulan nesnenin kendisini temsil eder
    def __init__(self, ad, yazar, sayfa):
        self.ad = ad
        self.yazar = yazar
        self.sayfa = sayfa
        self.odunc_alindi = False

    def odunc_al(self):
        if self.odunc_alindi:
            print(f"'{self.ad}' zaten baskasinda.")
        else:
            self.odunc_alindi = True
            print(f"'{self.ad}' odunc alindi.")

    def iade_et(self):
        self.odunc_alindi = False
        print(f"'{self.ad}' iade edildi.")

    # __str__ print(nesne) deyince ekrana ne yazilacagini belirler
    def __str__(self):
        durum = "oduncte" if self.odunc_alindi else "rafta"
        return f"{self.ad} - {self.yazar} ({self.sayfa} sayfa) [{durum}]"


k1 = Kitap("suc ve ceza", "dostoyevski", 687)
k2 = Kitap("1984", "george orwell", 328)

print("kutuphane:", Kitap.kutuphane_adi)
print(k1)
print(k2)

k1.odunc_al()
k1.odunc_al()
print("guncel durum:", k1)
k1.iade_et()
