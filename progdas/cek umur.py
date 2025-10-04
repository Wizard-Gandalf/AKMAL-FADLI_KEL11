print("=== Program Cek Umur ===")

umur = int(input("Masukkan umur Anda: "))

if umur < 0:
    print("Umur tidak valid.")
elif umur <= 5:
    print("Kategori: Balita")
elif umur <= 12:
    print("Kategori: Anak-anak")
elif umur <= 17:
    print("Kategori: Remaja")
elif umur <= 59:
    print("Kategori: Dewasa")
else:
    print("Kategori: Lansia")
