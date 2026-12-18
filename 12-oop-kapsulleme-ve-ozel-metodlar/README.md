# 12 - oop: kapsulleme ve ozel metodlar

`_korumali` ve `__gizli` alanlar, `@property` / setter ile kontrollu erisim ve ozel (`dunder`) metodlar (`__len__`, `__eq__`, `__repr__`).

## notlar

- basina tek alt cizgi `_alan` koymak "bunu disardan kurcalama" demek, cift alt cizgi `__bakiye` ise python tarafindan isim gizlemeye (name mangling) ugruyor.
- `@property` sayesinde bir metodu parantezsiz sanki normal ozellikmis gibi (`h1.bakiye`) okuyabiliyoruz, `@bakiye.setter` ile de eksi deger atanmasini engelleyebiliyoruz.
- `__len__` ve `__eq__` yazinca kendi sinifimizda `len(h1)` ve `h1 == h2` calisir hale geliyor.

## calistirma

```bash
python main.py
```

## cikti

```text
hesap 1: BankaHesabi(sahip='emre', bakiye=1300)
bakiye property: 1300
hata: bakiye eksi olamaz!
eksi deneme sonrasi bakiye: 1300
yapilan islem sayisi len(h1): 2
h1 == h2 (bakiyeler esit mi?): True
```
