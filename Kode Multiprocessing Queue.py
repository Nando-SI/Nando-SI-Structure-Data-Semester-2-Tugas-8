# How to use multiprocessing.Queue as a FIFO queue:

from multiprocessing import Queue  # Mengimpor Queue dari library multiprocessing

if __name__ == "__main__":  # untuk multiprocessing di Windows/macOS agar tidak error
    customQueue = Queue(maxsize=3)  # Inisialisasi antrean dengan kapasitas maksimal 3 elemen
    customQueue.put(1)  # Memasukkan angka 1 ke dalam antrean (Enqueue)
    customQueue.put(2)  # Memasukkan angka 2 ke dalam antrean
    customQueue.put(3)  # Memasukkan angka 3 ke dalam antrean

    print(f"Item yang diambil: {customQueue.get()}")  # Mengambil data tertua/pertama (1)
    print(f"Apakah antrean kosong? {customQueue.empty()}")  # Mengecek sisa antrean (masih ada 2 dan 3)

# jawaban/output :

# Item yang diambil: 1
# Apakah antrean kosong? False

# Penjelasan:
# - Queue dari multiprocessing digunakan untuk komunikasi antar proses, mirip dengan queue biasa tapi aman untuk digunakan dalam konteks multiprocessing.
# - maxsize=3 membatasi antrean hanya bisa menampung 3 elemen, jika lebih akan menunggu sampai ada ruang.
# - put() menambahkan elemen ke antrean, get() mengambil elemen tertua (FIFO), dan empty() memeriksa apakah antrean kosong atau tidak.
# - Output menunjukkan bahwa angka 1 berhasil diambil dari antrean, dan masih ada elemen lain (2 dan 3) sehingga antrean tidak kosong.