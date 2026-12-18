SORULAR = [
    ("Türkiye'nin başkenti neresidir?", "ankara"),
    ("Python'u kim geliştirdi?", "guido van rossum"),
    ("2 üzeri 5 kaçtır?", "32"),
    ("Bir yılda kaç ay var?", "12"),
]

puan = 0
for soru, cevap in SORULAR:
    if input(soru + " ").strip().lower() == cevap:
        print("Doğru ✓")
        puan += 1
    else:
        print(f"Yanlış ✗ (Cevap: {cevap})")

print(f"\nPuanın: {puan}/{len(SORULAR)}")
