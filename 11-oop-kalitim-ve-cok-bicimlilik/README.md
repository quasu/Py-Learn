# 11 - oop: kalitim ve cok bicimlilik

bir siniftan miras alma (inheritance), `super().__init__` kullanimi, metod ezme (overriding) ve cok bicimlilik (polymorphism).

## notlar

- `class Yazilimci(Calisan):` yazarak `Calisan` sinifinin ozelliklerini tekrar yazmadan devralabiliyoruz.
- `super().__init__(...)` ust sinifin kurucu metodunu cagirir.
- ayni listedeki farkli alt sinif nesnelerine ayni metod adiyla (`kisi.bilgi_ver()`) seslenince her biri kendi sinifindaki versiyonu calistiriyor (cok bicimlilik).

## calistirma

```bash
python main.py
```

## cikti

```text
mehmet | maas: 30000 tl -> prim: 3000 tl
ada (yazilimci - python) | maas: 45000 tl -> prim: 9000 tl
cem (tasarimci - figma) | maas: 38000 tl -> prim: 3800 tl
```
