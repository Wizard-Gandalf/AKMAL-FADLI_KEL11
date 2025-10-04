import random

# ====== Konfigurasi Papan ======
LADDERS = {
    3: 11,   # tangga dari 3 ke 11
    6: 17    # tangga dari 6 ke 17
}
SNAKES = {
    14: 4,   # ular dari 14 ke 4
    19: 8    # ular dari 19 ke 8
}
FINAL_TILE = 20

def lempar_dadu():
    return random.randint(1, 6)

def gerak(posisi, langkah):
    if posisi + langkah > FINAL_TILE:
        return posisi
    return posisi + langkah

def cek_ular_tangga(posisi):
    if posisi in LADDERS:
        return LADDERS[posisi], f"naik tangga ke {LADDERS[posisi]}"
    if posisi in SNAKES:
        return SNAKES[posisi], f"digigit ular turun ke {SNAKES[posisi]}"
    return posisi, ""

def giliran_pemain(nama, posisi):
    input(f"\nGiliran {nama}, tekan ENTER untuk lempar dadu...")
    dadu = lempar_dadu()
    print(f"{nama} melempar dadu: {dadu}")

    posisi_baru = gerak(posisi, dadu)
    if posisi_baru == posisi and posisi != FINAL_TILE:
        print(f"Tidak bisa melewati {FINAL_TILE}, tetap di {posisi}.")
    else:
        print(f"Bergerak dari {posisi} ke {posisi_baru}.")
        posisi, info = cek_ular_tangga(posisi_baru)
        if info:
            print(f"{nama} {info}.")

    return posisi

def main():
    print("=== Game Ular Tangga (1–20) ===")
    pemain = input("Masukkan nama pemain: ").strip() or "Pemain"
    posisi = 0

    while posisi < FINAL_TILE:
        posisi = giliran_pemain(pemain, posisi)

    print(f"\nSelamat {pemain}, kamu berhasil mencapai petak {FINAL_TILE}!")

if __name__ == "__main__":
    main()
