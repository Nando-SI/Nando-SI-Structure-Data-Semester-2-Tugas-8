# Create Stack with min method

class Node():  # Mendefinisikan class Node untuk struktur Linked List
    def __init__(self, value=None, next = None):  # Inisialisasi node
        self.value = value  # Menyimpan nilai data
        self.next = next  # Pointer ke node berikutnya
    
    def __str__(self):  # Representasi string untuk mencetak urutan node
        string = str(self.value)  # Mengubah nilai saat ini menjadi string
        if self.next:  # Jika ada node berikutnya
            string += ',' + str(self.next)  # Tambahkan koma dan panggil rekursif node selanjutnya
        return string  # Mengembalikan hasil gabungan string

class Stack():  # Implementasi Stack dengan fitur pencarian nilai minimum O(1)
    def __init__(self):  # Konstruktor Stack
        self.top = None  # Penunjuk ke elemen teratas stack utama
        self.minNode = None  # Penunjuk ke elemen teratas stack pembantu nilai minimum
    
    def min(self):  # Method untuk mendapatkan nilai terkecil di stack saat ini
        if not self.minNode:  # Jika stack kosong
            return None  # Tidak ada nilai minimum
        return self.minNode.value  # Mengambil nilai teratas dari stack minNode
    
    def push(self, item):  # Menambahkan elemen baru ke dalam stack
        if self.minNode and (self.minNode.value < item): # Jika item baru lebih besar dari minimum saat ini, simpan kembali minimum lama
            self.minNode = Node(value = self.minNode.value, next=self.minNode) # Buat node baru dengan nilai minimum lama dan hubungkan ke node minimum sebelumnya
        else:  # Jika item baru lebih kecil atau ini elemen pertama, jadikan minimum baru
            self.minNode = Node(value = item, next=self.minNode) # Buat node baru dengan nilai item dan hubungkan ke node minimum sebelumnya
        self.top = Node(value=item, next=self.top)  # Tambahkan item ke stack utama
    
    def pop(self):  # Mengambil dan menghapus elemen teratas
        if not self.top:  # Validasi jika stack kosong
            return None  # Tidak ada elemen untuk diambil
        self.minNode = self.minNode.next  # Buang catatan minimum elemen tersebut
        item = self.top.value  # Ambil nilai dari stack utama
        self.top = self.top.next  # Geser penunjuk top ke elemen di bawahnya
        return item  # Kembalikan nilai yang diambil

customStack = Stack()  # Membuat objek Stack
customStack.push(5)  # Stack: [5], Min: 5
print(customStack.min())  # Output: 5
customStack.push(6)  # Stack: [6, 5], Min: 5
print(customStack.min())  # Output: 5
customStack.push(3)  # Stack: [3, 6, 5], Min: 3
print(customStack.min())  # Output: 3
customStack.pop()  # Stack: [6, 5], Min: 5
print(customStack.min())  # Output: 5

# jawaban/output :

# 5
# 5
# 3
# 5