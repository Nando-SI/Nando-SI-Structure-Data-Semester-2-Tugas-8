# Stack of Plates

class PlateStack():  # Membuat class PlateStack (kumpulan beberapa stack)
    def __init__(self, capacity):  # Konstruktor dengan parameter kapasitas tiap sub-stack
        self.capacity = capacity  # Menentukan batas maksimal tiap tumpukan
        self.stacks = []  # List untuk menampung sub-stack (list di dalam list)
    
    def __str__(self):  # Method untuk representasi string
        return str(self.stacks)  # Harus diubah ke string agar tidak error saat print(objek)
    
    def push(self, item):  # Method untuk menambah piring (elemen)
        if len(self.stacks) > 0 and (len(self.stacks[-1])) < self.capacity: # Jika ada stack dan stack terakhir belum penuh
            self.stacks[-1].append(item)  # Masukkan ke stack terakhir
        else:  # Jika stack masih kosong atau stack terakhir sudah penuh
            self.stacks.append([item])  # Buat stack baru dan masukkan item
    
    def pop(self):  # Method untuk mengambil elemen teratas (LIFO)
        while len(self.stacks) and len(self.stacks[-1]) == 0:  # Bersihkan stack kosong di akhir
            self.stacks.pop()  # Hapus list kosong tersebut
        if len(self.stacks) == 0:  # Jika benar-benar tidak ada data
            return None  # Mengembalikan None
        else:  # Jika ada data
            return self.stacks[-1].pop()  # Ambil dari stack paling belakang/atas
    
    def pop_at(self, stackNumber):  # Method untuk mengambil elemen dari sub-stack tertentu
        if 0 <= stackNumber < len(self.stacks) and len(self.stacks[stackNumber]) > 0:  # Validasi indeks
            return self.stacks[stackNumber].pop()  # Ambil elemen dari sub-stack yang dipilih
        else:  # Jika indeks tidak valid atau sub-stack kosong
            return None  # Mengembalikan None

customStack = PlateStack(2)  # Inisialisasi dengan kapasitas 2 piring per stack
customStack.push(1)  # Stacks: [[1]]
customStack.push(2)  # Stacks: [[1, 2]]
customStack.push(3)  # Stacks: [[1, 2], [3]]
customStack.push(4)  # Stacks: [[1, 2], [3, 4]]
print(customStack.pop_at(1))  # Mengambil dari stack indeks 1 (Output: 4)

# jawaban/output :

# 4