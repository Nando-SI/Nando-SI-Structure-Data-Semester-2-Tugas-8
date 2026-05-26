import queue as q  # Mengimpor modul queue bawaan Python

customQueue = q.Queue(maxsize=3)  # Membuat objek antrean dengan kapasitas maksimal 3
print(customQueue.empty())  # Mengecek apakah antrean kosong (Output: True)
customQueue.put(1)  # Memasukkan angka 1 ke antrean
customQueue.put(2)  # Memasukkan angka 2 ke antrean
customQueue.put(3)  # Memasukkan angka 3 ke antrean (Antrean sekarang penuh)
print(customQueue.full())  # Mengecek apakah antrean sudah penuh (Output: True)
print(customQueue.get())  # Mengambil dan menghapus elemen pertama/tertua (Output: 1)
print(customQueue.qsize())  # Mengecek jumlah elemen yang tersisa (Output: 2)

# jawaban/output :

# True
# True
# 1
# 2