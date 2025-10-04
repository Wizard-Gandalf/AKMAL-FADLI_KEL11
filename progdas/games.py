import random

print("=== Game Suit (Batu - Gunting - Kertas) ===")

pilihan = ["batu", "gunting", "kertas"]

while True:
    # Input pemain
    pemain = input("Pilih (batu/gunting/kertas) atau 'q' untuk keluar: ").lower()
    if pemain == 'q':
        print("Terima kasih sudah bermain!")
        break
    if pemain not in pilihan:
        print("Pilihan tidak valid, coba lagi.")
        continue

    # Pilihan komputer
    komputer = random.choice(pilihan)
    print(f"Komputer memilih: {komputer}")

    # Pengkondisian untuk menentukan pemenang
    if pemain == komputer:
        print("Seri!")
    elif (pemain == "batu" and komputer == "gunting") or \
         (pemain == "gunting" and komputer == "kertas") or \
         (pemain == "kertas" and komputer == "batu"):
        print("Kamu menang!")
    else:
        print("Komputer menang!")

    print("-" * 30)
