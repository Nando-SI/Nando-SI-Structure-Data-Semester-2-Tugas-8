# Soal 4 (Sedang) – Simulasi Antrian Rumah Sakit Prioritas

# Sebuah rumah sakit memiliki dua jenis antrean:

# Pasien Darurat
# Pasien Umum

# Buat program menggunakan dua Queue sehingga:

# Pasien darurat selalu dilayani lebih dahulu.
# Jika tidak ada pasien darurat, layani pasien umum.
# Input berupa daftar pasien dan jenisnya.
# Program menampilkan urutan pelayanan seluruh pasien.
# Contoh Input:
# 5

# Andi Umum
# Budi Darurat
# Citra Umum
# Dewi Darurat
# Eka Umum
# Contoh Output:
# Urutan Pelayanan:
# Budi
# Dewi
# Andi
# Citra
# Eka
# Konsep yang diuji:
# Multiple Queue
# Prioritas sederhana
# FIFO pada masing-masing queue

from collections import deque

antrian_darurat = deque()
antrian_umum = deque()

n = int(input("Jumlah pasien: "))

for i in range(n):
    
    data = input(
        "Masukkan Nama dan Jenis (Umum/Darurat): "
    ).split()
    
    nama = data[0]
    jenis = data[1].lower()
    
    if jenis == "darurat":
        antrian_darurat.append(nama)
        
    else:
        antrian_umum.append(nama)
        
print("\nUrutan Pelayanan:")

while antrian_darurat or antrian_umum:
    
    if antrian_darurat:
        print(antrian_darurat.popleft())
        
    elif antrian_umum:
        print(antrian_umum.popleft())

# jawaban/output :

# Jumlah pasien: 5
# Masukkan Nama dan Jenis (Umum/Darurat): andi umum
# Masukkan Nama dan Jenis (Umum/Darurat): budi darurat
# Masukkan Nama dan Jenis (Umum/Darurat): citra umum
# Masukkan Nama dan Jenis (Umum/Darurat): dewi darurat
# Masukkan Nama dan Jenis (Umum/Darurat): eka umum

# Urutan Pelayanan:
# budi
# dewi
# andi
# citra
# eka