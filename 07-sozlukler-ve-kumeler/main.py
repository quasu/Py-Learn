# sozluk (dict) anahtar-deger ciftleri tutar
ogrenci = {
    "ad": "selin",
    "numara": 204,
    "bolum": "fizik",
}

# olmayan anahtari [] ile ararsak hata verir, get() kullanirsak varsayilan deger doner
print("ogrenci adi:", ogrenci["ad"])
print("ortalama:", ogrenci.get("ortalama", "henuz girilmedi"))

ogrenci["ortalama"] = 3.55
print("anahtarlar:", list(ogrenci.keys()))
for anahtar, deger in ogrenci.items():
    print(f"  {anahtar}: {deger}")

# kume (set) ayni elemani birden fazla tutmaz ve sirasizdir
a_grubu = {"python", "c", "sql", "python"}  # ikinci python otomatik silinir
b_grubu = {"python", "rust", "go"}

print("\na grubu:", sorted(a_grubu))
print("ortak diller (kesisim):", sorted(a_grubu & b_grubu))
print("tum diller (birlesim):", sorted(a_grubu | b_grubu))
print("sadece a grubunda (fark):", sorted(a_grubu - b_grubu))
