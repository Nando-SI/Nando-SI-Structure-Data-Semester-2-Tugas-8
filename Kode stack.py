class MultiStack:  # Membuat class MultiStack untuk mengelola 3 stack dalam 1 array

    def __init__(self, stacksize):  # Konstruktor dengan parameter ukuran tiap stack
        self.numstacks = 3  # Menentukan jumlah stack (3 buah)
        self.array = [0] * (stacksize * self.numstacks)  # Inisialisasi array tunggal untuk semua data
        self.sizes = [0] * self.numstacks  # List untuk melacak jumlah elemen di setiap stack
        self.stacksize = stacksize  # Kapasitas maksimum masing-masing stack
        print(self.array)  # Mencetak kondisi awal array utama
        print(self.sizes)  # Mencetak ukuran awal masing-masing stack

    def Push(self, item, stacknum):  # Menambahkan elemen ke stack tertentu (0, 1, atau 2)
        if self.IsFull(stacknum):  # Validasi apakah stack tujuan sudah penuh
            raise Exception('Stack is full')  # Munculkan error jika kapasitas penuh
        self.sizes[stacknum] += 1  # Tambah jumlah elemen pada stack tersebut
        self.array[self.IndexOfTop(stacknum)] = item  # Simpan item ke posisi yang tepat di array

    def Pop(self, stacknum):  # Mengambil dan menghapus elemen teratas dari stack tertentu
        if self.IsEmpty(stacknum):  # Validasi apakah stack tujuan kosong
            raise Exception('Stack is empty')  # Munculkan error jika tidak ada data
        value = self.array[self.IndexOfTop(stacknum)]  # Ambil nilai teratas berdasarkan index
        self.array[self.IndexOfTop(stacknum)] = 0  # Reset posisi tersebut menjadi 0
        self.sizes[stacknum] -= 1  # Kurangi jumlah elemen pada stack tersebut
        return value  # Kembalikan nilai yang diambil

    def Peek(self, stacknum):  # Melihat elemen teratas tanpa menghapusnya
        if self.IsEmpty(stacknum):  # Validasi jika stack kosong
            raise Exception('Stack is empty')  # Munculkan error jika kosong
        return self.array[self.IndexOfTop(stacknum)]  # Kembalikan nilai di posisi teratas

    def IsEmpty(self, stacknum):  # Mengecek apakah stack tertentu kosong
        return self.sizes[stacknum] == 0  # True jika ukurannya nol

    def IsFull(self, stacknum):  # Mengecek apakah stack tertentu penuh
        return self.sizes[stacknum] == self.stacksize  # True jika ukuran sama dengan kapasitas

    def IndexOfTop(self, stacknum):  # Menghitung posisi index teratas di array utama
        offset = stacknum * self.stacksize  # Hitung titik mulai (base) stack dalam array
        return offset + self.sizes[stacknum] - 1  # Kembalikan posisi index relatif ke ukuran

stack = MultiStack(1)  # Inisialisasi MultiStack dengan kapasitas 1 elemen per stack

# jawaban/output :

# [0, 0, 0]
# [0, 0, 0]