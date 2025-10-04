def segitiga_pascal(n):
    for i in range(n):
        print(" " * (n - i), end="")

        angka = 1
        for j in range(i + 1):
            print(angka, end=" ")
            angka = angka * (i - j) // (j + 1)
        print()  
 

print("Segitiga Pascal Kelompok 11")
n = int(input("Masukkan jumlah baris: "))
segitiga_pascal(n)

