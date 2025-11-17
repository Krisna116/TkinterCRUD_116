import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3

# Fungsi untuk membuat database dan tabel
def buat_database():
    conn = sqlite3.connect('nilai_siswa.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS nilai_siswa (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_siswa TEXT NOT NULL,
            biologi REAL NOT NULL,
            fisika REAL NOT NULL,
            inggris REAL NOT NULL,
            prediksi_fakultas TEXT NOT NULL
        )
    ''')
    
    conn.commit()
    conn.close()

# Fungsi untuk prediksi fakultas
def prediksi_fakultas(biologi, fisika, inggris):
    nilai_dict = {
        'Biologi': biologi,
        'Fisika': fisika,
        'Inggris': inggris
    }
    
    # Cari nilai tertinggi
    mapel_tertinggi = max(nilai_dict, key=nilai_dict.get)
    
    if mapel_tertinggi == 'Biologi':
        return 'Kedokteran'
    elif mapel_tertinggi == 'Fisika':
        return 'Teknik'
    else:  # Inggris
        return 'Bahasa'

# Fungsi untuk submit data
def submit_data():
    try:
        # Ambil data dari entry
        nama = entry_nama.get().strip()
        biologi = entry_biologi.get().strip()
        fisika = entry_fisika.get().strip()
        inggris = entry_inggris.get().strip()
        
        # Validasi input kosong
        if not nama or not biologi or not fisika or not inggris:
            messagebox.showwarning("Input Kosong", "Semua field harus diisi!")
            return
        
        # Konversi nilai ke float
        nilai_biologi = float(biologi)
        nilai_fisika = float(fisika)
        nilai_inggris = float(inggris)
        
        # Validasi rentang nilai
        if not (0 <= nilai_biologi <= 100 and 0 <= nilai_fisika <= 100 and 0 <= nilai_inggris <= 100):
            messagebox.showerror("Input Error", "Nilai harus antara 0-100!")
            return
        
        # Prediksi fakultas
        hasil_prediksi = prediksi_fakultas(nilai_biologi, nilai_fisika, nilai_inggris)
        
        # Simpan ke database
        conn = sqlite3.connect('nilai_siswa.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO nilai_siswa (nama_siswa, biologi, fisika, inggris, prediksi_fakultas)
            VALUES (?, ?, ?, ?, ?)
        ''', (nama, nilai_biologi, nilai_fisika, nilai_inggris, hasil_prediksi))
        
        conn.commit()
        conn.close()
        
        # Tampilkan hasil
        hasil_text = f"Nama: {nama}\n"
        hasil_text += f"Biologi: {nilai_biologi}\n"
        hasil_text += f"Fisika: {nilai_fisika}\n"
        hasil_text += f"Inggris: {nilai_inggris}\n"
        hasil_text += f"\nPrediksi Fakultas: {hasil_prediksi}"
        
        label_hasil.config(text=hasil_text, fg="green")
        
        messagebox.showinfo("Berhasil", f"Data berhasil disimpan!\nPrediksi Fakultas: {hasil_prediksi}")
        
        # Update tabel
        tampilkan_data()
        
        # Reset form
        reset_form()
        
    except ValueError:
        messagebox.showerror("Input Error", "Nilai harus berupa angka!")
    except Exception as e:
        messagebox.showerror("Error", f"Terjadi kesalahan: {str(e)}")

# Fungsi untuk reset form
def reset_form():
    entry_nama.delete(0, tk.END)
    entry_biologi.delete(0, tk.END)
    entry_fisika.delete(0, tk.END)
    entry_inggris.delete(0, tk.END)
    entry_nama.focus()

# Fungsi untuk menampilkan data dari database
def tampilkan_data():
    # Hapus data lama di treeview
    for item in tree.get_children():
        tree.delete(item)
    
    # Ambil data dari database
    conn = sqlite3.connect('nilai_siswa.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM nilai_siswa ORDER BY id DESC')
    rows = cursor.fetchall()
    
    # Masukkan data ke treeview
    for row in rows:
        tree.insert('', tk.END, values=row)
    
    conn.close()

# Buat database saat aplikasi dimulai
buat_database()

# Buat window utama
root = tk.Tk()
root.title("Aplikasi Prediksi Fakultas Pilihan")
root.geometry("800x700")
root.resizable(False, False)

# Header
frame_header = tk.Frame(root, bg="#2196F3", pady=15)
frame_header.pack(fill=tk.X)

tk.Label(
    frame_header,
    text="APLIKASI PREDIKSI FAKULTAS PILIHAN",
    font=("Arial", 16, "bold"),
    bg="#2196F3",
    fg="white"
).pack()

# Frame Input
frame_input = tk.LabelFrame(root, text="Input Data Siswa", font=("Arial", 12, "bold"), padx=20, pady=20)
frame_input.pack(padx=20, pady=20, fill=tk.BOTH)

# Nama Siswa
tk.Label(frame_input, text="Nama Siswa:", font=("Arial", 10)).grid(row=0, column=0, sticky="w", pady=10)
entry_nama = tk.Entry(frame_input, font=("Arial", 10), width=30)
entry_nama.grid(row=0, column=1, pady=10, padx=10)

# Nilai Biologi
tk.Label(frame_input, text="Nilai Biologi:", font=("Arial", 10)).grid(row=1, column=0, sticky="w", pady=10)
entry_biologi = tk.Entry(frame_input, font=("Arial", 10), width=30)
entry_biologi.grid(row=1, column=1, pady=10, padx=10)

# Nilai Fisika
tk.Label(frame_input, text="Nilai Fisika:", font=("Arial", 10)).grid(row=2, column=0, sticky="w", pady=10)
entry_fisika = tk.Entry(frame_input, font=("Arial", 10), width=30)
entry_fisika.grid(row=2, column=1, pady=10, padx=10)

# Nilai Inggris
tk.Label(frame_input, text="Nilai Inggris:", font=("Arial", 10)).grid(row=3, column=0, sticky="w", pady=10)
entry_inggris = tk.Entry(frame_input, font=("Arial", 10), width=30)
entry_inggris.grid(row=3, column=1, pady=10, padx=10)

# Frame Button
frame_button = tk.Frame(frame_input)
frame_button.grid(row=4, column=0, columnspan=2, pady=20)

tk.Button(
    frame_button,
    text="SUBMIT",
    command=submit_data,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 11, "bold"),
    width=15,
    cursor="hand2"
).pack(side=tk.LEFT, padx=5)

tk.Button(
    frame_button,
    text="RESET",
    command=reset_form,
    bg="#f44336",
    fg="white",
    font=("Arial", 11, "bold"),
    width=15,
    cursor="hand2"
).pack(side=tk.LEFT, padx=5)

# Label Hasil Prediksi
label_hasil = tk.Label(
    root,
    text="",
    font=("Arial", 11),
    justify=tk.LEFT,
    fg="blue"
)
label_hasil.pack(pady=10)

# Frame Tabel Data
frame_tabel = tk.LabelFrame(root, text="Data Tersimpan", font=("Arial", 12, "bold"), padx=10, pady=10)
frame_tabel.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

# Scrollbar
scrollbar = ttk.Scrollbar(frame_tabel)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# Treeview
columns = ('ID', 'Nama Siswa', 'Biologi', 'Fisika', 'Inggris', 'Prediksi Fakultas')
tree = ttk.Treeview(frame_tabel, columns=columns, show='headings', yscrollcommand=scrollbar.set)

# Definisi kolom
tree.heading('ID', text='ID')
tree.heading('Nama Siswa', text='Nama Siswa')
tree.heading('Biologi', text='Biologi')
tree.heading('Fisika', text='Fisika')
tree.heading('Inggris', text='Inggris')
tree.heading('Prediksi Fakultas', text='Prediksi Fakultas')

# Lebar kolom
tree.column('ID', width=50, anchor=tk.CENTER)
tree.column('Nama Siswa', width=150)
tree.column('Biologi', width=80, anchor=tk.CENTER)
tree.column('Fisika', width=80, anchor=tk.CENTER)
tree.column('Inggris', width=80, anchor=tk.CENTER)
tree.column('Prediksi Fakultas', width=150, anchor=tk.CENTER)

tree.pack(fill=tk.BOTH, expand=True)
scrollbar.config(command=tree.yview)

# Info
tk.Label(
    root,
    text="Kriteria: Nilai tertinggi menentukan fakultas → Biologi: Kedokteran | Fisika: Teknik | Inggris: Bahasa",
    font=("Arial", 9),
    fg="gray"
).pack(side=tk.BOTTOM, pady=10)

# Tampilkan data awal
tampilkan_data()

# Focus ke entry nama
entry_nama.focus()

root.mainloop()