# 05 - donguler (for ve while)

`for` dongusu, `range()`, `enumerate()`, `while` dongusu, `break` ve `continue` kullanimi.

## notlar

- `range(1, 6)` 1'den baslar ama 6'yi dahil etmez (1, 2, 3, 4, 5 uretir).
- hem indeksi hem elemani lazimsa `range(len(...))` yerine `enumerate()` kullanmak daha pythonic duruyor.
- `continue` mevcut turu atlar, `break` donguyu bitirir.

## calistirma

```bash
python main.py
```

## cikti

```text
for + range(1, 6): 1 2 3 4 5 
1. renk: kirmizi
2. renk: mavi
3. renk: yesil
geri sayim: 3 2 1 
tek sayilar (7de dur): 1 3 5 7 
```
