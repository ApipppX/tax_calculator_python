# 💰 Kalkulator Pajak

Sebuah aplikasi *desktop* modern berbasis antarmuka grafis (GUI) untuk mensimulasikan perhitungan harga transaksi komersial. Aplikasi ini dirancang untuk menghitung harga final suatu produk secara otomatis setelah dipotong diskon dan ditambah Pajak Pertambahan Nilai (PPN).

Sangat cocok digunakan sebagai modul tambahan untuk pengembangan sistem *Point of Sale* (POS) atau manajemen inventaris.

## ✨ Fitur Unggulan

- 🎨 **Antarmuka Modern (UI/UX):** Dibangun menggunakan `customtkinter`, memberikan tampilan yang elegan, sudut membulat (*rounded corners*), dan efek *hover* yang mulus.
- 🌓 **Dark Mode Support:** Otomatis menyesuaikan dengan tema gelap (Dark Mode) atau terang (Light Mode) dari sistem operasi bawaan Windows/macOS kamu.
- 🧮 **Perhitungan Bertingkat Akurat:** Menghitung nilai diskon terlebih dahulu sebelum menerapkan persentase PPN pada harga yang sudah didiskon.
- 💵 **Auto-Formatting Rupiah:** Hasil perhitungan otomatis dikonversi ke dalam format mata uang Rupiah (contoh: `Rp 1.500.000`) agar sangat mudah dibaca.
- 🛡️ **Penanganan Error (Error Handling):** Dilengkapi sistem perlindungan dari *crash* akibat salah ketik (misal: otomatis mengonversi tanda koma menjadi titik pada input persentase).

## 📸 Tangkapan Layar Aplikasi
*(Ganti teks ini dengan menaruh gambar screenshot aplikasimu di sini, format: `![Screenshot](screenshot.png)`)*

## 🛠️ Prasyarat & Instalasi

Pastikan kamu sudah menginstal **Python 3.x** di komputermu. Aplikasi ini memerlukan pustaka pihak ketiga `customtkinter`.

1. **Clone repositori ini:**
   ```bash
   git clone [https://github.com/ApipppX/tax_calculator_python.git](https://github.com/ApipppX/tax_calculator_python.git)