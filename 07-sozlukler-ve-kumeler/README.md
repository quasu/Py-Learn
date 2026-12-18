# 07 - sozlukler ve kumeler

`dict` (anahtar-deger ciftleri) ve `set` (tekrarsiz eleman kumeleri) veri yapilari.

## notlar

- sozlukte `ogrenci["olmayan_key"]` hata firlatir (`KeyError`), ama `ogrenci.get("olmayan_key", varsayilan)` guvenli sekilde varsayilani doner.
- `set` icinde ayni eleman iki kere tutulmaz, tekrarlayanlari otomatik temizler.
- `&` kesisim, `|` birlesim, `-` fark islemleri icin kullanilir.

## calistirma

```bash
python main.py
```

## cikti

```text
ogrenci adi: selin
ortalama: henuz girilmedi
anahtarlar: ['ad', 'numara', 'bolum', 'ortalama']
  ad: selin
  numara: 204
  bolum: fizik
  ortalama: 3.55

a grubu: ['c', 'python', 'sql']
ortak diller (kesisim): ['python']
tum diller (birlesim): ['c', 'go', 'python', 'rust', 'sql']
sadece a grubunda (fark): ['c', 'sql']
```
