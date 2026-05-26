class Node:  # Mendefinisikan class Node sebagai elemen dasar stack
    def __init__(self, value = None):  # Inisialisasi node baru
        self.value = value  # Menyimpan nilai data
        self.next = None  # Pointer ke elemen di bawahnya (node selanjutnya)

class LinkedList:  # Class untuk manajemen rantai node
    def __init__(self):  # Konstruktor Linked List
        self.head = None  # Head menunjuk ke elemen teratas stack
    
    def __iter__(self):  # Membuat list agar bisa di-iterasi (looping)
        curNode = self.head  # Mulai dari elemen paling atas
        while curNode:  # Selama node tidak kosong
            yield curNode  # Mengembalikan node satu per satu
            curNode = curNode.next  # Pindah ke node di bawahnya

class Stack:  # Implementasi struktur data Stack
    def __init__(self):  # Konstruktor Stack
        self.LinkedList = LinkedList()  # Menggunakan Linked List sebagai wadah data
    
    def __str__(self):  # Mewakili isi stack dalam bentuk string
        values = [str(x.value) for x in self.LinkedList]  # Mengambil semua nilai dari atas ke bawah
        return '\n'.join(values)  # Menggabungkan nilai dengan baris baru
    
    def isEmpty(self):  # Mengecek apakah stack kosong
        if self.LinkedList.head == None:  # Jika head tidak menunjuk ke mana pun
            return True  # Berarti kosong
        else:  # Jika head memiliki tujuan
            return False  # Berarti ada isinya

    def push(self, value):  # Menambahkan elemen ke puncak stack
        node = Node(value)  # Membuat node baru
        node.next = self.LinkedList.head  # Hubungkan node baru ke head lama
        self.LinkedList.head = node  # Jadikan node baru sebagai head (puncak)
    
    def pop(self):  # Mengambil dan menghapus elemen teratas
        if self.isEmpty():  # Validasi jika stack kosong
            return "There is not any element in the stack"  # Pesan jika tidak ada data
        else:  # Jika ada isinya
            nodeValue = self.LinkedList.head.value  # Simpan nilai teratas
            self.LinkedList.head = self.LinkedList.head.next  # Geser head ke elemen di bawahnya
            return nodeValue  # Mengembalikan nilai yang diambil
    
    def peek(self):  # Melihat elemen teratas tanpa menghapusnya
        if self.isEmpty():  # Validasi jika stack kosong
            return "There is not any element in the stack"  # Pesan jika tidak ada data
        else:  # Jika ada isinya
            nodeValue = self.LinkedList.head.value  # Ambil nilai teratas
            return nodeValue  # Mengembalikan nilai tersebut
    
    def delete(self):  # Menghapus seluruh isi stack
        self.LinkedList.head = None  # Memutus rantai dari head
    
customStack = Stack()  # Membuat objek Stack baru
customStack.push(1)  # Memasukkan 1 (paling bawah)
customStack.push(2)  # Memasukkan 2
customStack.push(3)  # Memasukkan 3 (paling atas)

print(customStack.peek())  # Mencetak elemen teratas (Output: 3)

# jawaban/output :

# 3