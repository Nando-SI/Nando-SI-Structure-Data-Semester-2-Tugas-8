# Soal 1 (Sederhana) – Simulasi Stack Buku

# Buatlah program Python yang mensimulasikan tumpukan buku menggunakan Stack.

# Ketentuan:
# Gunakan list Python sebagai stack.
# Program menerima jumlah buku yang akan ditambahkan.
# Setiap buku memiliki judul.
# Setelah semua buku dimasukkan, tampilkan isi stack dari atas ke bawah.
# Lakukan operasi pop() sebanyak satu kali untuk mengambil buku paling atas.
# Tampilkan isi stack setelah pengambilan buku.
# Contoh Input:
# 3
# Algoritma
# Struktur Data
# Python Dasar
# Contoh Output:
# Isi Stack:
# Python Dasar
# Struktur Data
# Algoritma

# Buku yang diambil: Python Dasar

# Isi Stack setelah pop:
# Struktur Data
# Algoritma
# Konsep yang diuji:
# Stack, push(), pop(), Traversal stack

stack_buku = []

n = int(input("Masukkan jumlah buku: "))

for i in range(n):
    judul = input(f"Judul buku ke-{i+1}: ")
    stack_buku.append(judul)

print("\nIsi Stack:")
for buku in reversed(stack_buku):
    print(buku)

if stack_buku:
    buku_diambil = stack_buku.pop()
    print("\nBuku yang diambil:", buku_diambil)

print("\nIsi Stack setelah pop:")
for buku in reversed(stack_buku):
    print(buku)

# jawaban/output :

# Masukkan jumlah buku: 3
# Judul buku ke-1: algoritma
# Judul buku ke-2: struktur data
# Judul buku ke-3: python dasar

# Isi Stack:
# python dasar
# struktur data
# algoritma

# Buku yang diambil: python dasar

# Isi Stack setelah pop:
# struktur data
# algoritma