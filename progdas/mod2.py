menu = int(input("Pilih menu (1-3): "))

match menu:
    case 1:
        print("Nasi Goreng")
    case 2:
        print("Mie Ayam")
    case 3:
        print("Bakso")
    case _:
        print("Menu tidak tersedia")
