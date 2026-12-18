# python'da suslu parantez yok, girintiler (4 bosluk) blogu belirler
puan = 82
odev_tamam = True

if puan >= 85 and odev_tamam:
    harf = "aa"
elif puan >= 70 and odev_tamam:
    harf = "bb"
elif puan >= 50:
    harf = "cc"
else:
    harf = "ff"

print(f"puan: {puan}, odev: {odev_tamam} -> harf notu: {harf}")

# in operatoru ile bir seyin icinde olup olmadigina bakabiliyoruz
dersler = ["matematik", "fizik", "algoritma"]
if "algoritma" in dersler and not ("kimya" in dersler):
    print("algoritma var ama kimya listede yok")

# tek satirlik kosul (ternary)
durum = "gecti" if puan >= 50 else "kaldi"
print("tek satir kontrol:", durum)
