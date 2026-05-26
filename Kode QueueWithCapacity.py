class Queue:  # Membuat class Queue dengan kapasitas tetap (Circular Queue)
    def __init__(self, maxSize):  # Konstruktor dengan parameter ukuran maksimal
        self.items = maxSize * [None]  # Menyiapkan list dengan ukuran tertentu berisi None
        self.maxSize = maxSize  # Menyimpan kapasitas maksimal antrean
        self.start = -1  # Penunjuk indeks elemen pertama (awalnya -1)
        self.top = -1  # Penunjuk indeks elemen terakhir (awalnya -1)
    
    def __str__(self):  # Method untuk mencetak representasi isi antrean
        values = [str(x) for x in self.items]  # Mengubah setiap elemen (termasuk None) ke string
        return ' '.join(values)  # Menggabungkan elemen dengan spasi
    
    def isFull(self):  # Method untuk mengecek apakah antrean sudah penuh
        if self.top + 1 == self.start:  # Kondisi jika top sudah mengejar start dari belakang
            return True  # Antrean penuh
        elif self.start == 0 and self.top + 1 == self.maxSize:  # Kondisi jika top di akhir dan start di awal
            return True  # Antrean penuh
        else:  # Jika tidak memenuhi kondisi di atas
            return False  # Antrean belum penuh
    
    def isEmpty(self):  # Method untuk mengecek apakah antrean kosong
        if self.top == -1:  # Jika penunjuk top masih di -1
            return True  # Berarti antrean kosong
        else:  # Jika top tidak di -1
            return False  # Berarti antrean ada isinya
    
    def enqueue(self, value):  # Method untuk memasukkan data ke antrean
        if self.isFull():  # Cek apakah antrean penuh sebelum menambah
            return "The queue is full"  # Pesan jika tidak bisa menambah data
        else:  # Jika masih ada ruang
            if self.top + 1 == self.maxSize:  # Jika top berada di indeks terakhir list
                self.top = 0  # Putar kembali ke indeks 0 (Circular logic)
            else:  # Jika top belum di akhir list
                self.top += 1  # Geser posisi top ke depan
                if self.start == -1:  # Jika ini adalah elemen pertama yang masuk
                    self.start = 0  # Set start ke indeks 0
            self.items[self.top] = value  # Simpan nilai pada posisi top saat ini
            return "The element is inserted at the end of Queue"  # Pesan sukses
    
    def dequeue(self):  # Method untuk mengambil data dari antrean (FIFO)
        if self.isEmpty():  # Cek apakah antrean kosong sebelum mengambil
            return "There is not any element in the Queue"  # Pesan jika tidak ada data
        else:  # Jika ada data
            firstElement = self.items[self.start]  # Ambil data pada posisi start
            start = self.start  # Simpan posisi start lama untuk proses penghapusan
            if self.start == self.top:  # Jika elemen yang diambil adalah satu-satunya di antrean
                self.start = -1  # Reset penunjuk start
                self.top = -1  # Reset penunjuk top
            elif self.start + 1 == self.maxSize:  # Jika start berada di indeks terakhir list
                self.start = 0  # Putar kembali start ke indeks 0
            else:  # Jika start tidak di akhir dan bukan elemen terakhir
                self.start += 1  # Geser posisi start ke depan
            self.items[start] = None  # Hapus data lama dengan menggantinya ke None
            return firstElement  # Mengembalikan data yang diambil
    
    def peek(self):  # Method untuk melihat elemen paling depan tanpa menghapus
        if self.isEmpty():  # Cek jika antrean kosong
            return "There is not any element in the Queue"  # Pesan jika kosong
        else:  # Jika ada isinya
            return self.items[self.start]  # Kembalikan data pada posisi start
    
    def delete(self):  # Method untuk menghapus total seluruh isi antrean
        self.items = self.maxSize * [None]  # Reset list kembali menjadi berisi None
        self.top = -1  # Reset penunjuk top
        self.start = -1  # Reset penunjuk start

customQueue = Queue(3)  # Inisialisasi antrean dengan kapasitas 3
customQueue.enqueue(1)  # Isi antrean dengan 1
customQueue.enqueue(2)  # Isi antrean dengan 2
customQueue.enqueue(3)  # Isi antrean dengan 3 (Antrean penuh)
customQueue.delete()  # Hapus seluruh antrean
print(customQueue)  # Mencetak representasi list (Output: None None None)

# jawaban/output :
# None None None