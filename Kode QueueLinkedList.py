class Node:  # Mendefinisikan class Node sebagai elemen dasar
    def __init__(self, value=None):  # Konstruktor untuk inisialisasi node
        self.value = value  # Menyimpan nilai/data di dalam node
        self.next = None  # Penunjuk ke node berikutnya (awalnya kosong)
    
    def __str__(self):  # Method untuk mengubah node menjadi string
        return str(self.value)  # Mengembalikan nilai node dalam bentuk teks

class LinkedList:  # Class pendukung untuk mengatur urutan node
    def __init__(self):  # Konstruktor Linked List
        self.head = None  # Menunjuk ke node pertama (depan)
        self.tail = None  # Menunjuk ke node terakhir (belakang)
    
    def __iter__(self):  # Membuat objek agar bisa diulang (looping)
        curNode = self.head  # Mulai dari node paling depan
        while curNode:  # Selama node tidak kosong
            yield curNode  # Mengembalikan node satu per satu
            curNode = curNode.next  # Geser ke node selanjutnya

class Queue:  # Implementasi struktur data Queue (antrean)
    def __init__(self):  # Konstruktor Queue
        self.linkedList = LinkedList()  # Menggunakan Linked List sebagai penyimpanan
    
    def __str__(self):  # Method untuk mencetak seluruh isi antrean
        values = [str(x) for x in self.linkedList]  # Mengambil semua nilai node
        return ' '.join(values)  # Menggabungkan nilai dengan spasi
    
    def enqueue(self, value):  # Method untuk menambah elemen (di belakang)
        newNode = Node(value)  # Membuat node baru dengan nilai input
        if self.linkedList.head == None:  # Jika antrean masih kosong
            self.linkedList.head = newNode  # Node baru menjadi head
            self.linkedList.tail = newNode  # Node baru juga menjadi tail
        else:  # Jika sudah ada isinya
            self.linkedList.tail.next = newNode  # Hubungkan tail lama ke node baru
            self.linkedList.tail = newNode  # Perbarui tail ke node baru
    
    def isEmpty(self):  # Method untuk mengecek apakah antrean kosong
        if self.linkedList.head == None:  # Jika head kosong
            return True  # Berarti antrean kosong
        else:  # Jika head ada isinya
            return False  # Berarti antrean tidak kosong
    
    def dequeue(self):  # Method untuk mengambil elemen (dari depan)
        if self.isEmpty():  # Cek jika kosong
            return "There is not any node in the Queue"  # Pesan jika tidak ada data
        else:  # Jika ada isinya
            tempNode = self.linkedList.head  # Simpan node depan di variabel sementara
            if self.linkedList.head == self.linkedList.tail:  # Jika hanya ada 1 node
                self.linkedList.head = None  # Kosongkan head
                self.linkedList.tail = None  # Kosongkan tail
            else:  # Jika lebih dari 1 node
                self.linkedList.head = self.linkedList.head.next  # Pindahkan head ke node kedua
            return tempNode  # Mengembalikan node yang dikeluarkan
    
    def peek(self):  # Method untuk melihat elemen paling depan tanpa menghapus
        if self.isEmpty():  # Cek jika kosong
            return "There is not any node in the Queue"  # Pesan jika kosong
        else:  # Jika ada isinya
            return self.linkedList.head  # Mengembalikan node posisi paling depan
    
    def delete(self):  # Method untuk menghapus seluruh antrean
        self.linkedList.head = None  # Memutus akses ke head
        self.linkedList.tail = None  # Memutus akses ke tail

custQueue = Queue()  # Membuat objek antrean baru
custQueue.enqueue(1)  # Menambah angka 1
custQueue.enqueue(2)  # Menambah angka 2
custQueue.enqueue(3)  # Menambah angka 3
print(custQueue)  # Mencetak antrean (Output: 1 2 3)
print(custQueue.peek())  # Melihat elemen terdepan (Output: 1)
print(custQueue)  # Memastikan elemen 1 tidak terhapus (Output: 1 2 3)

# jawaban/output :

# 1 2 3
# 1
# 1 2 3