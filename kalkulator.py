# kalkulator.py - Kalkulator interaktif berbasis menu
# Penulis: Fahmi Muhammad Akmal (NIM 105841105624)


def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


OPERASI = {
    "1": ("+", tambah),
    "2": ("-", kurang),
}


def rapikan(x):
    if isinstance(x, float) and x.is_integer():
        return int(x)
    return x


def tampilkan_menu():
    print("=== Kalkulator Interaktif ===")
    print("1. Tambah")
    print("2. Kurang")
    print("0. Keluar")


def hitung(pilihan):
    simbol, fungsi = OPERASI[pilihan]
    a = float(input("Angka pertama: "))
    b = float(input("Angka kedua: "))
    hasil = fungsi(a, b)
    print(f"Hasil: {rapikan(a)} {simbol} {rapikan(b)} = {rapikan(hasil)}")


def main():
    while True:
        tampilkan_menu()
        try:
            pilihan = input("Pilih menu: ").strip()
        except EOFError:
            print()
            break
        if pilihan == "0":
            print("Terima kasih telah memakai kalkulator.")
            break
        if pilihan in OPERASI:
            hitung(pilihan)
        else:
            print("Pilihan tidak dikenal, coba lagi.")


if __name__ == "__main__":
    main()
