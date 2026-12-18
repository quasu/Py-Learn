# 02 - degiskenler ve veri tipleri

temel veri tipleri (`int`, `float`, `str`, `bool`), `type()` ile tip kontrolu ve tur donusumleri.

## notlar

- degisken tanimlarken tip yazmaya gerek yok, python degerine bakip otomatik anliyor.
- `int("45")` stringi sayiya cevirir ama `int(3.99)` yuvarlama yapmaz, kusurati direkt atar (`3`).
- `bool(0)` ve bos string `False`, diger dolu degerler genelde `True` doner.

## calistirma

```bash
python main.py
```

## cikti

```text
yas: 20 -> tipi: <class 'int'>
ortalama: 3.42 -> tipi: <class 'float'>
isim: deniz -> tipi: <class 'str'>
aktif_mi: True -> tipi: <class 'bool'>
donusturulmus toplam: 60
int(3.99): 3
float(7): 7.0
bool(0): False | bool('a'): True
```
