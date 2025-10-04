def faktor_prima(n):
    faktor = []
    pembagi = 2
    while n > 1:
        while n % pembagi == 0:
            faktor.append(pembagi)
            n //= pembagi
        pembagi += 1
    return faktor

# Input dari pengguna
n = int(input("Masukkan angka: "))
print(f"Faktor prima dari {n} adalah: {faktor_prima(n)}")

11