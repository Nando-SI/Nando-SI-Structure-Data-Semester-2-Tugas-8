# Sort a stack with the smallest on top using only a single temporary stack.

from inspect import stack  # Mengimpor fungsi stack dari library inspect

def sort_stack(stack):  # Fungsi utama pengurutan stack
  temp = Stack()  # Stack pembantu untuk menampung data terurut sementara
  while stack.top is not None:  # Loop selama stack asli belum kosong
    tmp_val = stack.pop()  # Ambil elemen teratas dari stack asli
    while temp.top is not None and temp.top.data > tmp_val:  # Bandingkan data temp dengan data baru
      stack.push(temp.pop())  # Pindahkan balik ke asli jika data temp lebih besar
    temp.push(tmp_val)  # Masukkan data ke posisi yang benar di stack temp

  while temp.top is not None:  # Pindahkan semua elemen dari temp kembali ke stack asli
    stack.push(temp.pop())  # Mengembalikan urutan agar angka terkecil di puncak
  return stack  # Mengembalikan objek stack yang sudah terurut

class Stack():  # Class Stack menggunakan implementasi Linked List
  def __init__(self):  # Inisialisasi stack
    self.top = None  # Pointer ke elemen paling atas
  
  def __str__(self):  # Method representasi teks isi stack
    return str(self.top)  # Memanggil rekursi string dari Node top
  
  def push(self, item):  # Menambahkan data ke puncak tumpukan
    self.top = Node(item, self.top)  # Buat node baru dan jadikan top
  
  def pop(self):  # Mengambil dan menghapus data teratas (LIFO)
    if not self.top:  # Validasi jika stack kosong
      return None  # Menghindari error pop pada stack kosong
    item = self.top  # Simpan node yang akan diambil
    self.top = self.top.next  # Pindahkan penunjuk top ke bawah
    return item.data  # Kembalikan nilainya saja

class Node():  # Struktur data dasar untuk Linked List
  def __init__(self, data=None, next=None):  # Inisialisasi node
    self.data, self.next = data, next  # Simpan data dan referensi node selanjutnya
  
  def __str__(self):  # Format string untuk menampilkan isi node berantai
    return str(self.data) + ',' + str(self.next)  # Gabungkan data dengan elemen di bawahnya

import unittest  # Mengimpor modul pengujian Python

class Test(unittest.TestCase):  # Class untuk pengujian unit (unit testing)
  def test_sort_stack(self):  # Fungsi pengujian untuk logika sort_stack
    self.assertEqual(str(sort_stack(Stack())), "None")  # Cek penanganan stack kosong
    stack = Stack()  # Membuat objek stack baru
    stack.push(10)  # Masukkan data acak
    stack.push(30)  # Masukkan data acak
    stack.push(70)  # Masukkan data acak
    stack.push(40)  # Masukkan data acak
    stack.push(80)  # Masukkan data acak
    stack.push(20)  # Masukkan data acak
    stack.push(90)  # Masukkan data acak
    stack.push(50)  # Masukkan data acak
    stack.push(60)  # Masukkan data acak
    self.assertEqual(str(stack), "60,50,90,20,80,40,70,30,10,None")  # Cek urutan sebelum diurutkan
    self.assertEqual(str(sort_stack(stack)), "10,20,30,40,50,60,70,80,90,None")  # Cek hasil pengurutan

if __name__ == "__main__":  # Menjalankan pengujian saat script dieksekusi
    unittest.main()  # Eksekusi seluruh skenario pengujian di class Test

# jawaban/output :

# .
# ----------------------------------------------------------------------
# Ran 1 test in 0.000s
# 
# OK