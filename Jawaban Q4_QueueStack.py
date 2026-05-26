# Implement a queue using two stacks.

class Stack():  # Membuat class Stack (LIFO) sebagai komponen dasar
  def __init__(self):  # Inisialisasi objek Stack
    self.list = []  # Menggunakan list Python untuk menyimpan data
  
  def __len__(self):  # Method agar objek Stack bisa menggunakan fungsi len()
    return len(self.list)  # Mengembalikan jumlah elemen dalam list
  
  def push(self, item):  # Method untuk memasukkan data ke tumpukan teratas
    self.list.append(item)  # Menambah elemen di akhir list
  
  def pop(self):  # Method untuk mengambil dan menghapus data teratas
    if len(self.list) == 0:  # Jika tumpukan kosong
      return None  # Mengembalikan None untuk menghindari error
    return self.list.pop()  # Mengambil elemen terakhir dari list

class QueueviaStack():  # Implementasi Queue (FIFO) menggunakan dua Stack
  def __init__(self):  # Konstruktor Queue
    self.inStack = Stack()  # Stack utama untuk menampung data masuk
    self.outStack = Stack()  # Stack pembantu untuk membalik urutan data
  
  def enqueue(self, item):  # Method untuk memasukkan data (Enqueue)
    self.inStack.push(item)  # Langsung memasukkan ke inStack
  
  def dequeue(self):  # Method untuk mengambil data tertua (Dequeue)
    while len(self.inStack):  # Selama inStack masih ada isinya
      self.outStack.push(self.inStack.pop())  # Pindahkan semua ke outStack agar urutan terbalik
    result = self.outStack.pop()  # Ambil elemen paling bawah (sekarang berada di atas di outStack)
    while len(self.outStack):  # Kembalikan semua sisa elemen ke inStack
      self.inStack.push(self.outStack.pop())  # Menjaga urutan asli di inStack
    return result  # Mengembalikan data pertama yang masuk tadi
  
customQueue = QueueviaStack()  # Membuat objek antrean baru
customQueue.enqueue(1)  # Masuk: [1]
customQueue.enqueue(2)  # Masuk: [1, 2]
customQueue.enqueue(3)  # Masuk: [1, 2, 3]
print(customQueue.dequeue())  # Mengeluarkan angka tertua (Output: 1)
customQueue.enqueue(4)  # Masuk: [2, 3, 4]
print(customQueue.dequeue())  # Mengeluarkan angka tertua berikutnya (Output: 2)

# jawaban/output :

# 1
# 2