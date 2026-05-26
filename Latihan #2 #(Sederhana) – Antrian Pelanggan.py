# Soal 2 (Sederhana) – Antrian Pelanggan
# Buatlah program Python yang mensimulasikan Queue pada loket pembayaran.

# Ketentuan:
# Gunakan collections.deque.
# Input jumlah pelanggan.
# Simpan nama pelanggan ke dalam queue.
# Layani pelanggan pertama menggunakan operasi dequeue.
# Tampilkan pelanggan yang dilayani dan sisa antrean.
# Contoh Input:
# 4
# Andi
# Budi
# Citra
# Dewi
# Contoh Output:
# Pelanggan dilayani: Andi

# Sisa antrean:
# Budi
# Citra
# Dewi
# Konsep yang diuji:
# Queue
# enqueue
# dequeue
# FIFO

from collections import deque

antrian = deque()

n = int(input("Masukkan jumlah pelanggan: "))

for i in range(n):
    nama = input(f"Nama pelanggan ke-{i+1}: ")
    antrian.append(nama)

if antrian:
    dilayani = antrian.popleft()
    print("\nPelanggan dilayani:", dilayani)

print("\nSisa antrean:")
for pelanggan in antrian:
    print(pelanggan)

# jawaban/output :

# Masukkan jumlah pelanggan: 4
# Nama pelanggan ke-1: andi
# Nama pelanggan ke-2: budi
# Nama pelanggan ke-3: citra
# Nama pelanggan ke-4: dewi

# Pelanggan dilayani: andi

# Sisa antrean:
# budi
# citra
# dewi