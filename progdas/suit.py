import random

print("=== Game Suit (Batu - Gunting - Kertas) ===")
print("Mode: Best of 3 (siapa yang duluan menang 2 ronde)")

pilihan = ["batu", "gunting", "kertas"]
skor_pemain = 0
skor_komputer = 0

while skor_pemain < 2 and skor_komputer < 2:
    pemain = input("\nPilih (batu/gunting/kertas): ").lower()
    if pemain not in pilihan:
        print("Pilihan tidak valid, coba lagi.")
        continue

    komputer = random.choice(pilihan)
    print(f"Komputer memilih: {komputer}")

    if pemain == komputer:
        print("Seri!")
    elif (pemain == "batu" and komputer == "gunting") or \
         (pemain == "gunting" and komputer == "kertas") or \
         (pemain == "kertas" and komputer == "batu"):
        print("Kamu menang ronde ini!")
        skor_pemain += 1
    else:
        print("Komputer menang ronde ini!")
        skor_komputer += 1

    print(f"Skor sementara -> Kamu: {skor_pemain} | Komputer: {skor_komputer}")

# Tentukan pemenang akhir
print("\n=== Hasil Akhir ===")
if skor_pemain > skor_komputer:
    print("Selamat! Kamu menang Best of 3 🎉")
else:
    print("Komputer menang Best of 3 😅")
