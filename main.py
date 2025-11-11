while True:
    print("""
=== MENU SEDERHANA ===
1. 10 bilangan pertama
2. Bilangan genap 1-20
3. Jumlah 1-100
4. Keluar
""")

    p = input("Pilih menu: ")

    if p == "1":
        print(*range(1, 11))
    elif p == "2":
        print(*range(2, 21, 2))
    elif p == "3":
        print("Jumlah:", sum(range(1, 101)))
    elif p == "4":
        break
    else:
        print("Pilihan tidak valid!")