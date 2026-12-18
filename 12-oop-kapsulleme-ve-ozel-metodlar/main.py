class BankaHesabi:
    def __init__(self, sahip, baslangic_bakiye=0):
        self.sahip = sahip
        self._banka_kodu = "tr00"        # tek alt cizgi: disardan dokunma uyarisi (protected gibi)
        self.__bakiye = baslangic_bakiye  # cift alt cizgi: name mangling ile gizlenir (private)
        self.__islemler = []

    # @property sayesinde metodu degisken gibi okuyabiliyoruz (hesap.bakiye)
    @property
    def bakiye(self):
        return self.__bakiye

    @bakiye.setter
    def bakiye(self, yeni_deger):
        if yeni_deger < 0:
            print("hata: bakiye eksi olamaz!")
            return
        self.__bakiye = yeni_deger

    def para_yatir(self, miktar):
        if miktar > 0:
            self.__bakiye += miktar
            self.__islemler.append(f"+{miktar}")

    def para_cek(self, miktar):
        if 0 < miktar <= self.__bakiye:
            self.__bakiye -= miktar
            self.__islemler.append(f"-{miktar}")
        else:
            print("yetersiz bakiye veya gecersiz miktar.")

    # ozel (dunder) metodlar: len(), == ve print/repr davranislarini ozellestirir
    def __len__(self):
        return len(self.__islemler)

    def __eq__(self, diger):
        if not isinstance(diger, BankaHesabi):
            return False
        return self.__bakiye == diger.__bakiye

    def __repr__(self):
        return f"BankaHesabi(sahip='{self.sahip}', bakiye={self.__bakiye})"


h1 = BankaHesabi("emre", 1000)
h2 = BankaHesabi("asli", 1300)

h1.para_yatir(500)
h1.para_cek(200)
print("hesap 1:", h1)
print("bakiye property:", h1.bakiye)

# setter kontrolu testi
h1.bakiye = -50
print("eksi deneme sonrasi bakiye:", h1.bakiye)

print("yapilan islem sayisi len(h1):", len(h1))
print("h1 == h2 (bakiyeler esit mi?):", h1 == h2)
