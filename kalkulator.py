# kalkulator.py - Kalkulator interaktif berbasis menu
# Penulis: Fahmi Muhammad Akmal (NIM 105841105624)


def tampilkan_menu():
    print("=== Kalkulator Interaktif ===")
    print("0. Keluar")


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
        print("Pilihan tidak dikenal, coba lagi.")


if __name__ == "__main__":
    main()
