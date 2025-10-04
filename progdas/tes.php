def segitiga_pascal(n):
    for i in range(n):
        # beri spasi agar berbentuk segitiga
        print(" " * (n - i), end="")

        angka = 1
        for j in range(i + 1):
            print(angka, end=" ")
            # rumus kombinasi: C(i, j+1) = C(i, j) * (i-j) / (j+1)
            angka = angka * (i - j) // (j + 1)
        print()  # ganti baris

# Program utama
print("Segitiga Pascal Kelompok XX")
n = int(input("Masukkan jumlah baris: "))
segitiga_pascal(n)
