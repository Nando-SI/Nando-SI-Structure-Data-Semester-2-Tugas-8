# Soal 5 (Proyek) – Sistem Manajemen Browser History dan Download Manager

# Buatlah aplikasi Python berbasis menu yang menggabungkan Stack dan Queue.

# Fitur 1: Browser History (Stack)

# Menu:

# 1. Kunjungi Halaman
# 2. Kembali (Back)
# 3. Tampilkan Riwayat

# Ketentuan:

# Setiap URL yang dikunjungi disimpan dalam stack.
# Tombol Back mengambil halaman terakhir menggunakan pop().
# Riwayat ditampilkan dari halaman terbaru ke terlama.
# Fitur 2: Download Manager (Queue)

# Menu:

# 4. Tambah Download
# 5. Proses Download
# 6. Tampilkan Antrian Download

# Ketentuan:

# File baru masuk ke queue.
# Download diproses berdasarkan urutan masuk (FIFO).
# Saat diproses, file pertama keluar dari queue.
# Fitur 3: Statistik Sistem

# Menu:

# 7. Statistik

# Tampilkan:

# Jumlah halaman yang pernah dikunjungi.
# Jumlah halaman yang masih tersimpan di history.
# Jumlah file yang sudah selesai di-download.
# Jumlah file yang masih menunggu download.
# Fitur 4: Keluar Program
# 0. Exit
# Contoh Tampilan Program
# ===== MENU =====
# 1. Kunjungi Halaman
# 2. Back
# 3. Tampilkan History
# 4. Tambah Download
# 5. Proses Download
# 6. Tampilkan Queue Download
# 7. Statistik
# 0. Keluar
# Kriteria Penilaian
# Aspek	Bobot
# Implementasi Stack 20%
# Implementasi Queue 20%
# Logika Program 20%
# Struktur Kode dan Fungsi 20%
# Tampilan dan Interaksi Menu 20%
# Konsep yang diuji:
# Stack, Queue, Struktur data dinamis, Modular programming, Menu interaktif, Pengolahan data menggunakan fungsi dan perulangan

from collections import deque

# ==================================================
# Struktur Data
# ==================================================

history = []
download_queue = deque()

total_kunjungan = 0
download_selesai = 0


# ==================================================
# Fungsi Browser History
# ==================================================

# Mengunjungi halaman
def kunjungi_halaman():
    global total_kunjungan

    url = input("Masukkan URL: ")

    history.append(url)

    total_kunjungan += 1

    print("Halaman berhasil dikunjungi.")


# Kembali ke halaman sebelumnya
def back():
    if len(history) == 0:
        print("History kosong.")
    else:
        halaman = history.pop()
        print("Kembali dari:", halaman)


# Menampilkan history browser
def tampil_history():
    if len(history) == 0:
        print("History kosong.")
        return

    print("\n===== HISTORY =====")

    for halaman in reversed(history):
        print(halaman)


# ==================================================
# Fungsi Download Manager
# ==================================================

# Menambahkan file download
def tambah_download():
    file = input("Nama file: ")

    download_queue.append(file)

    print("File masuk antrian download.")


# Memproses download
def proses_download():
    global download_selesai

    if len(download_queue) == 0:
        print("Tidak ada file dalam antrian.")
    else:
        file = download_queue.popleft()

        download_selesai += 1

        print("Download selesai:", file)


# Menampilkan antrian download
def tampil_download():
    if len(download_queue) == 0:
        print("Antrian kosong.")
        return

    print("\n===== ANTRIAN DOWNLOAD =====")

    for file in download_queue:
        print(file)


# ==================================================
# Statistik
# ==================================================

def statistik():

    print("\n===== STATISTIK =====")

    print("Total halaman dikunjungi :", total_kunjungan)

    print("History tersimpan        :", len(history))

    print("Download selesai        :", download_selesai)

    print("Download menunggu       :", len(download_queue))


# ==================================================
# Menu Program
# ==================================================

while True:

    print("\n===== MENU =====")
    print("1. Kunjungi Halaman")
    print("2. Back")
    print("3. Tampilkan History")
    print("4. Tambah Download")
    print("5. Proses Download")
    print("6. Tampilkan Download")
    print("7. Statistik")
    print("0. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        kunjungi_halaman()

    elif pilihan == "2":
        back()

    elif pilihan == "3":
        tampil_history()

    elif pilihan == "4":
        tambah_download()

    elif pilihan == "5":
        proses_download()

    elif pilihan == "6":
        tampil_download()

    elif pilihan == "7":
        statistik()

    elif pilihan == "0":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid.")

# jawaban/output :

# ===== MENU =====
# 1. Kunjungi Halaman
# 2. Back
# 3. Tampilkan History
# 4. Tambah Download
# 5. Proses Download
# 6. Tampilkan Download
# 7. Statistik
# 0. Keluar
# Pilih menu: 
# 1
# Masukkan URL: www.google.com
# Halaman berhasil dikunjungi.
# Pilih menu:
# 2
# Kembali dari: www.google.com
# Pilih menu:
# 3
# History kosong.
# Pilih menu:
# 4
# Nama file: file1.txt
# File masuk antrian download.
# Pilih menu:
# 5
# Download selesai: file1.txt
# Pilih menu:
# 6
# Antrian kosong.
# Pilih menu:
# 7
# ===== STATISTIK =====
# Total halaman dikunjungi : 1
# History tersimpan        : 0
# Download selesai        : 1
# Download menunggu       : 0
# Pilih menu:
# 0
# Program selesai.