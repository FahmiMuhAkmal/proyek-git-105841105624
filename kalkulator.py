# kalkulator.py - Kalkulator interaktif berbasis menu
# Penulis: Fahmi Muhammad Akmal (NIM 105841105624)

VERSI = "1.0.0"
riwayat = []


def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def kali(a, b):
    return a * b


def bagi(a, b):
    if b == 0:
        return "Error: pembagian dengan nol"
    return round(a / b, 2)


OPERASI = {
    "1": ("+", tambah),
    "2": ("-", kurang),
    "3": ("x", kali),
    "4": (":", bagi),
}


def rapikan(x):
    if isinstance(x, float) and x.is_integer():
        return int(x)
    return x


def tampilkan_menu():
    print(f"=== Kalkulator Interaktif Python v{VERSI} ===")
    print("1. Tambah")
    print("2. Kurang")
    print("3. Kali")
    print("4. Bagi")
    print("5. Lihat riwayat")
    print("0. Keluar")


def baca_angka(pesan):
    while True:
        teks = input(pesan).strip()
        try:
            return float(teks.replace(",", "."))
        except ValueError:
            print("Input harus berupa angka, coba lagi.")


def hitung(pilihan):
    simbol, fungsi = OPERASI[pilihan]
    a = baca_angka("Angka pertama: ")
    b = baca_angka("Angka kedua: ")
    hasil = fungsi(a, b)
    catatan = f"{rapikan(a)} {simbol} {rapikan(b)} = {rapikan(hasil)}"
    riwayat.append(catatan)
    print(f"Hasil: {catatan}")


def tampilkan_riwayat():
    if not riwayat:
        print("Belum ada perhitungan.")
        return
    for nomor, catatan in enumerate(riwayat, start=1):
        print(f"{nomor}. {catatan}")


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
        elif pilihan == "5":
            tampilkan_riwayat()
        else:
            print("Pilihan tidak dikenal, coba lagi.")


if __name__ == "__main__":
    main()
