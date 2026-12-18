# 09 - hata yonetimi ve dosya islemleri

`try / except / else / finally` bloklari ve `with open(...)` ile dosya yazip okuma.

## notlar

- `try` icinde hata cikarsa ilgili `except` calisir, hata cikmazsa `else` calisir, `finally` ise her durumda en sonda calisir.
- `with open(...)` kullaninca isimiz bitince dosyayi kapatmayi unutma derdi kalmiyor, bloktan cikarken kendi kapatiyor.
- ornek klasoru kirletmemek icin gecici olusturulan dosya script sonunda siliniyor.

## calistirma

```bash
python main.py
```

## cikti

```text
bolme denemesi bitti (20 / 4)
sonuc 1: 5.0
hata: sifira bolme yapilamaz!
bolme denemesi bitti (20 / 0)
sonuc 2: None

dosyadan okunan icerik:
1. python dosya islemleri
2. try-except bloklari
gecici dosya temizlendi.
```
