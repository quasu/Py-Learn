# ust sinif (base class)
class Calisan:
    def __init__(self, ad, maas):
        self.ad = ad
        self.maas = maas

    def bilgi_ver(self):
        return f"{self.ad} | maas: {self.maas} tl"

    def yillik_prim(self):
        return self.maas * 0.10


# alt sinif: Calisan'dan miras aliyor
class Yazilimci(Calisan):
    def __init__(self, ad, maas, dil):
        # super() ile ust sinifin __init__ metodunu cagiriyoruz, tekrar yazmiyoruz
        super().__init__(ad, maas)
        self.dil = dil

    # method overriding: ust siniftaki metodu kendi ihtiyacimiza gore eziyoruz
    def bilgi_ver(self):
        return f"{self.ad} (yazilimci - {self.dil}) | maas: {self.maas} tl"

    def yillik_prim(self):
        return self.maas * 0.20


class Tasarimci(Calisan):
    def __init__(self, ad, maas, arac):
        super().__init__(ad, maas)
        self.arac = arac

    def bilgi_ver(self):
        return f"{self.ad} (tasarimci - {self.arac}) | maas: {self.maas} tl"


ekip = [
    Calisan("mehmet", 30000),
    Yazilimci("ada", 45000, "python"),
    Tasarimci("cem", 38000, "figma"),
]

# cok bicimlilik (polymorphism): hepsi farkli sinif ama ayni metodla cagirabiliyoruz
for kisi in ekip:
    print(f"{kisi.bilgi_ver()} -> prim: {kisi.yillik_prim():.0f} tl")
