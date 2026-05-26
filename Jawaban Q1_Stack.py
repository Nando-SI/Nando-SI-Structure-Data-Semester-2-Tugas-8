# Use a single list to implement three stacks.

class MultiStack:  # Membuat class MultiStack untuk mengelola 3 stack dalam 1 list
    def __init__(self, stacksize):  # Konstruktor untuk menentukan kapasitas tiap stack
        self.numberstacks = 3  # Menetapkan jumlah total stack yaitu 3
        self.custList = [0] * (stacksize * self.numberstacks)  # Membuat satu list besar untuk semua data
        self.sizes = [0] * self.numberstacks  # Menyiapkan list untuk melacak jumlah isi tiap stack
        self.stacksize = stacksize  # Menyimpan kapasitas maksimal tiap stack
    
    def isFull(self, stacknum):  # Method untuk mengecek apakah stack tertentu penuh
        if self.sizes[stacknum] == self.stacksize:  # Jika jumlah elemen mencapai batas maksimal
            return True  # Mengembalikan True (penuh)
        else:  # Jika belum mencapai batas
            return False  # Mengembalikan False (belum penuh)
    
    def isEmpty(self, stacknum):  # Method untuk mengecek apakah stack tertentu kosong
        if self.sizes[stacknum] == 0:  # Jika jumlah elemen adalah nol
            return True  # Mengembalikan True (kosong)
        else:  # Jika ada elemennya
            return False  # Mengembalikan False (tidak kosong)
    
    def indexOfTop(self, stacknum):  # Menghitung indeks posisi teratas di list utama
        offset = stacknum * self.stacksize  # Mencari titik awal stack berdasarkan nomor stack
        return offset + self.sizes[stacknum] - 1  # Mengembalikan posisi indeks teratas saat ini
    
    def push(self, item, stacknum):  # Method untuk memasukkan data ke stack tertentu
        if self.isFull(stacknum):  # Validasi apakah stack sudah penuh
            return "The stack is full"  # Pesan jika tidak bisa menambah data
        else:  # Jika masih ada ruang
            self.sizes[stacknum] += 1  # Tambahkan jumlah elemen pada stack tersebut
            self.custList[self.indexOfTop(stacknum)] = item  # Simpan item pada posisi indeks yang tepat
    
    def pop(self, stacknum):  # Method untuk mengambil dan menghapus data teratas
        if self.isEmpty(stacknum):  # Validasi apakah stack kosong
            return "The stack is empty"  # Pesan jika tidak ada data yang bisa diambil
        else:  # Jika ada isinya
            value = self.custList[self.indexOfTop(stacknum)]  # Ambil nilai teratas
            self.custList[self.indexOfTop(stacknum)] = 0  # Reset posisi tersebut kembali ke 0
            self.sizes[stacknum] -= 1  # Kurangi jumlah elemen pada stack tersebut
            return value  # Kembalikan nilai yang diambil
    
    def peek(self, stacknum):  # Method untuk melihat data teratas tanpa menghapusnya
        if self.isEmpty(stacknum):  # Validasi jika stack kosong
            return "The stack is empty"  # Pesan jika kosong
        else:  # Jika ada isinya
            value = self.custList[self.indexOfTop(stacknum)]  # Ambil nilai teratas
            return value  # Kembalikan nilai tersebut

customStack = MultiStack(6)  # Membuat MultiStack dengan kapasitas 6 per stack
print(customStack.isFull(0))  # Cek apakah stack 0 penuh (Output: False)
print(customStack.isEmpty(1))  # Cek apakah stack 1 kosong (Output: True)
customStack.push(1, 0)  # Masukkan angka 1 ke stack 0
customStack.push(2, 0)  # Masukkan angka 2 ke stack 0 (menjadi elemen teratas)
customStack.push(3, 2)  # Masukkan angka 3 ke stack 2
print(customStack.pop(0))  # Mengambil elemen terakhir dari stack 0 (Output: 2)

# jawaban/output :

# False
# True
# 2