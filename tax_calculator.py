import customtkinter as ctk
from tkinter import messagebox

ctk.set_appearance_mode("System") 
ctk.set_default_color_theme("green") 

def format_rupiah(angka):
    return f"Rp {angka:,.0f}".replace(',', '.')

def hitung_total():
    try:
        harga_awal = float(entry_harga.get().replace(',', '.'))
        diskon_persen = float(entry_diskon.get().replace(',', '.') or 0)
        ppn_persen = float(entry_ppn.get().replace(',', '.') or 0)

        if harga_awal < 0 or diskon_persen < 0 or ppn_persen < 0:
            messagebox.showwarning("Peringatan", "Angka tidak boleh negatif!")
            return

        # Logika Perhitungan
        nilai_diskon = harga_awal * (diskon_persen / 100)
        harga_setelah_diskon = harga_awal - nilai_diskon
        nilai_ppn = harga_setelah_diskon * (ppn_persen / 100)
        harga_final = harga_setelah_diskon + nilai_ppn

        # Update Tampilan Hasil
        label_val_diskon.configure(text=format_rupiah(nilai_diskon))
        label_val_ppn.configure(text=format_rupiah(nilai_ppn))
        label_val_final.configure(text=format_rupiah(harga_final))

    except ValueError:
        messagebox.showerror("Error", "Masukkan format angka yang valid!")

def reset_form():
    entry_harga.delete(0, ctk.END)
    
    entry_diskon.delete(0, ctk.END)
    entry_diskon.insert(0, "0")
    
    entry_ppn.delete(0, ctk.END)
    entry_ppn.insert(0, "11") # Default PPN
    
    label_val_diskon.configure(text="Rp 0")
    label_val_ppn.configure(text="Rp 0")
    label_val_final.configure(text="Rp 0")

# --- Inisialisasi Aplikasi Utama ---
app = ctk.CTk()
app.title("Kalkulator Pajak")
app.geometry("420x600")
app.resizable(False, False)

# --- Judul Aplikasi ---
title_label = ctk.CTkLabel(app, text="Kalkulator Transaksi", font=("Segoe UI", 24, "bold"))
title_label.pack(pady=(30, 20))

# --- Frame Input ---
input_frame = ctk.CTkFrame(app, fg_color="transparent")
input_frame.pack(fill="x", padx=40)

# Input Harga
ctk.CTkLabel(input_frame, text="Harga Awal (Tanpa Titik):", font=("Segoe UI", 13)).pack(anchor="w")
entry_harga = ctk.CTkEntry(input_frame, placeholder_text="Contoh: 1500000", font=("Segoe UI", 14), height=40)
entry_harga.pack(fill="x", pady=(0, 15))

# Input Diskon
ctk.CTkLabel(input_frame, text="Potongan Diskon (%):", font=("Segoe UI", 13)).pack(anchor="w")
entry_diskon = ctk.CTkEntry(input_frame, font=("Segoe UI", 14), height=40)
entry_diskon.insert(0, "0")
entry_diskon.pack(fill="x", pady=(0, 15))

# Input PPN
ctk.CTkLabel(input_frame, text="Pajak / PPN (%):", font=("Segoe UI", 13)).pack(anchor="w")
entry_ppn = ctk.CTkEntry(input_frame, font=("Segoe UI", 14), height=40)
entry_ppn.insert(0, "12")
entry_ppn.pack(fill="x", pady=(0, 20))

# --- Tombol Aksi ---
btn_frame = ctk.CTkFrame(app, fg_color="transparent")
btn_frame.pack(fill="x", padx=40, pady=(0, 20))

btn_hitung = ctk.CTkButton(btn_frame, text="Hitung Total", font=("Segoe UI", 14, "bold"), height=45, command=hitung_total)
btn_hitung.pack(side="left", expand=True, fill="x", padx=(0, 5))

btn_reset = ctk.CTkButton(btn_frame, text="Reset", font=("Segoe UI", 14, "bold"), fg_color="#ef4444", hover_color="#dc2626", height=45, command=reset_form)
btn_reset.pack(side="right", expand=True, fill="x", padx=(5, 0))

# --- Frame Hasil (Card Style) ---
result_frame = ctk.CTkFrame(app, corner_radius=15)
result_frame.pack(fill="x", padx=40, pady=10, ipady=15)

# Baris Hasil Diskon
row_diskon = ctk.CTkFrame(result_frame, fg_color="transparent")
row_diskon.pack(fill="x", padx=20, pady=(10, 5))
ctk.CTkLabel(row_diskon, text="Nilai Diskon:", font=("Segoe UI", 13)).pack(side="left")
label_val_diskon = ctk.CTkLabel(row_diskon, text="Rp 0", font=("Segoe UI", 13), text_color="#ef4444")
label_val_diskon.pack(side="right")

# Baris Hasil PPN
row_ppn = ctk.CTkFrame(result_frame, fg_color="transparent")
row_ppn.pack(fill="x", padx=20, pady=5)
ctk.CTkLabel(row_ppn, text="Nilai PPN:", font=("Segoe UI", 13)).pack(side="left")
label_val_ppn = ctk.CTkLabel(row_ppn, text="Rp 0", font=("Segoe UI", 13), text_color="#10b981")
label_val_ppn.pack(side="right")

# Garis Pemisah
ctk.CTkFrame(result_frame, height=2, fg_color=("gray75", "gray30")).pack(fill="x", padx=20, pady=10)

# Baris Total Final
row_final = ctk.CTkFrame(result_frame, fg_color="transparent")
row_final.pack(fill="x", padx=20, pady=(0, 5))
ctk.CTkLabel(row_final, text="TOTAL TAGIHAN:", font=("Segoe UI", 14, "bold")).pack(side="left")
label_val_final = ctk.CTkLabel(row_final, text="Rp 0", font=("Segoe UI", 20, "bold"), text_color="#10b981")
label_val_final.pack(side="right")

# Menjalankan aplikasi
app.mainloop()