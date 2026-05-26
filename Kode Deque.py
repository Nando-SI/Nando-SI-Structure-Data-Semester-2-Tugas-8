# How to use collections.deque as a FIFO queue:

from collections import deque # Mengimpor class deque dari modul collections

customQueue = deque(maxlen=3) # Inisialisasi deque dengan kapasitas maksimal 3 elemen
print(f"Antrian awal: {customQueue}") # Mencetak kondisi awal antrean (kosong)

customQueue.append(1) # Memasukkan angka 1 ke dalam antrean
customQueue.append(2) # Memasukkan angka 2 ke dalam antrean
customQueue.append(3) # Memasukkan angka 3 ke dalam antrean
print(f"Antrian setelah diisi 3 item: {customQueue}") # Mencetak antrean yang sudah terisi penuh
customQueue.append(4) # Menambahkan angka 4, angka 1 otomatis keluar karena melebihi maxlen
print(f"Antrian setelah item ke-4 masuk (1 terbuang): {customQueue}") # Mencetak antrean setelah terjadi pergantian elemen tertua
if customQueue: # Memastikan antrean tidak kosong sebelum melakukan operasi hapus
    item_diambil = customQueue.popleft() # Mengambil elemen tertua (angka 2) dari posisi paling kiri
    print(f"Item yang diambil dari kiri: {item_diambil}") # Menampilkan elemen yang berhasil dikeluarkan
    print(f"Antrian sekarang: {customQueue}") # Menampilkan sisa elemen yang ada di antrean
print(f"Hasil clear(): {customQueue.clear()}") # Menghapus semua elemen dan menampilkan None
print(f"Antrian setelah clear: {customQueue}") # Mencetak kondisi antrean yang sudah bersih/kosong

# jawaban/output :

# Antrian awal: deque([], maxlen=3)
# Antrian setelah diisi 3 item: deque([1, 2, 3], maxlen=3)
# Antrian setelah item ke-4 masuk (1 terbuang): deque([2, 3, 4], maxlen=3)
# Item yang diambil dari kiri: 2
# Antrian sekarang: deque([3, 4], maxlen=3)
# Hasil clear(): None
# Antrian setelah clear: deque([], maxlen=3)