# List nama menu
menu = ["Butterscotch", "Caramel Latte", "Matcha"]

# Array
harga = [28000, 30000, 32000]

# Tuple data cabang Fore Coffee
cabang = ("Fore Coffee", "Bandung")

# Dictionary stok menu
stok = {
    "Butterscotch": 10,
    "Caramel Latte": 3,
    "Matcha": 7
}

# Menampilkan data cabang
print("=== DATA FORE COFFEE ===")
print("Nama Cafe :", cabang[0])
print("Lokasi :", cabang[1])

print("\n=== DAFTAR MENU ===")

# Perulangan untuk menampilkan menu, harga, dan stok
for i in range(len(menu)):
    print("Menu :", menu[i])
    print("Harga : Rp", harga[i])
    print("Stok :", stok[menu[i]])

    # Percabangan if untuk mengecek stok
    if stok[menu[i]] <= 3:
        print("Status : Stok Hampir Habis")
    else:
        print("Status : Stok Aman")

    print("-------------------")