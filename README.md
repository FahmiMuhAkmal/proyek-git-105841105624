# Kalkulator Interaktif

Proyek akhir Praktikum Git & GitHub: kalkulator berbasis menu di terminal, dengan
validasi input dan riwayat perhitungan.

## Cara Menjalankan

```
python3 kalkulator.py
```

## Fitur

- Menu interaktif di terminal; pilihan 0 untuk keluar
- Operasi tambah, kurang, kali, dan bagi (hasil bagi dibulatkan 2 desimal)
- Pembagian dengan nol menampilkan pesan error, program tidak berhenti
- Validasi input angka; koma diterima sebagai pemisah desimal (mis. 2,5)
- Riwayat perhitungan selama program berjalan

## Cara Memakai

| Menu | Fungsi |
|------|--------|
| 1 | Tambah dua angka |
| 2 | Kurangkan angka kedua dari angka pertama |
| 3 | Kalikan dua angka |
| 4 | Bagi angka pertama dengan angka kedua |
| 5 | Lihat riwayat perhitungan |
| 0 | Keluar |

Setelah memilih menu 1-4, masukkan angka pertama lalu angka kedua.

## Contoh Pengujian Cepat

Input dikirim lewat pipe: menu 1 (2 dan 3), menu 4 (8 dan 0), lalu 0 untuk keluar.

```
printf '1\n2\n3\n4\n8\n0\n0\n' | python3 kalkulator.py | grep Hasil
```

Keluaran (teks prompt ikut tampil di baris yang sama karena input tidak diketik manual):

```
Pilih menu: Angka pertama: Angka kedua: Hasil: 2 + 3 = 5
Pilih menu: Angka pertama: Angka kedua: Hasil: 8 : 0 = Error: pembagian dengan nol
```

## Penulis

Fahmi Muhammad Akmal (NIM 105841105624)
