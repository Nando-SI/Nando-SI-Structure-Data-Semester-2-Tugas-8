class Queue:  # Mendefinisikan class Queue menggunakan List
    def __init__(self):  # Konstruktor untuk inisialisasi Queue
        self.items = []  # Menggunakan list Python sebagai penyimpanan elemen
    
    def __str__(self):  # Method untuk representasi string dari Queue
        values = [str(x) for x in self.items]  # Mengubah setiap elemen menjadi string
        return ' '.join(values)  # Menggabungkan elemen dengan spasi
    
    def isEmpty(self):  # Method untuk mengecek apakah Queue kosong
        return not self.items  # Mengembalikan True jika list kosong, False jika ada isinya (lebih Pythonic)
    
    def enqueue(self, value):  # Method untuk menambahkan elemen ke akhir Queue (FIFO)
        self.items.append(value)  # Menambahkan nilai ke akhir list
    
    def dequeue(self):  # Method untuk mengambil elemen dari depan Queue (FIFO)
        if self.isEmpty():  # Validasi agar tidak error saat mengambil data dari antrean kosong
            return "There is not any element in the Queue"  # Pesan peringatan
        else:  # Catatan: pop(0) pada list memiliki kompleksitas waktu O(n)
            return self.items.pop(0)  # Mengambil elemen tertua (posisi paling depan)
    
    def peek(self):  # Method untuk melihat elemen paling depan tanpa menghapusnya
        if self.isEmpty():  # Memeriksa apakah Queue kosong
            return "There is not any element in the Queue"  # Pesan jika antrean kosong
        else: # Jika tidak kosong, kembalikan elemen pertama tanpa menghapusnya
            return self.items[0]  # Mengembalikan elemen pertama
    
    def delete(self):  # Method untuk menghapus seluruh isi Queue
        self.items = []  # Reset list menjadi kosong agar objek Queue tetap bisa digunakan kembali

# Contoh Penggunaan :
customQueue = Queue()  # Membuat objek Queue baru
customQueue.enqueue(1)  # Menambahkan elemen 1
customQueue.enqueue(2)  # Menambahkan elemen 2
customQueue.enqueue(3)  # Menambahkan elemen 3

print(f"Elemen terdepan: {customQueue.peek()}")  # Melihat data pertama (1)
print(f"Isi antrean: {customQueue}")  # Mencetak 1 2 3
customQueue.dequeue()  # Menghapus elemen pertama (1)
print(f"Setelah dequeue: {customQueue}")  # Mencetak 2 3
customQueue.delete()  # Membersihkan seluruh antrean
print(f"Apakah kosong setelah delete? {customQueue.isEmpty()}")  # Mengecek apakah antrean kosong (Output: True)

# jawaban/output :

# Elemen terdepan: 1
# Isi antrean: 1 2 3
# Setelah dequeue: 2 3
# Apakah kosong setelah delete? True