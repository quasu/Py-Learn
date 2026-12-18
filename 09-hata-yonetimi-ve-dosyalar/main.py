import os


def guvenli_bol(a, b):
    try:
        sonuc = a / b
    except ZeroDivisionError:
        print("hata: sifira bolme yapilamaz!")
        return None
    except TypeError:
        print("hata: sadece sayi girmelisin!")
        return None
    else:
        # hata cikmazsa burasi calisir
        return sonuc
    finally:
        # hata olsa da olmasa da her durumda calisir
        print(f"bolme denemesi bitti ({a} / {b})")


print("sonuc 1:", guvenli_bol(20, 4))
print("sonuc 2:", guvenli_bol(20, 0))

# with open kullaninca blok bitince dosya otomatik kapanir (close yazmaya gerek kalmaz)
dosya_yolu = os.path.join(os.path.dirname(__file__), "gecici_not.txt")

with open(dosya_yolu, "w", encoding="utf-8") as f:
    f.write("1. python dosya islemleri\n")
    f.write("2. try-except bloklari\n")

with open(dosya_yolu, "r", encoding="utf-8") as f:
    icerik = f.read().strip()

print("\ndosyadan okunan icerik:")
print(icerik)

# ornek klasoru temiz kalsin diye deneme dosyasini siliyoruz
os.remove(dosya_yolu)
print("gecici dosya temizlendi.")
