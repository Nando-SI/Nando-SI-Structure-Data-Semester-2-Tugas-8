# Implement a cat and dog queue for an animal shelter.

class AnimalShelter():  # Membuat class penampungan hewan
  def __init__(self):  # Inisialisasi objek
    self.cats = []  # Antrean untuk kucing
    self.dogs = []  # Antrean untuk anjing
    self.order = 0  # Penanda urutan kedatangan global (Timestamp)
  
  def enqueue(self, animal, type):  # Menambahkan hewan ke penampungan
    self.order += 1  # Naikkan urutan setiap ada hewan baru masuk
    if type == 'Cat':  # Jika tipenya kucing
      self.cats.append([animal, self.order])  # Simpan nama dan urutan masuknya
    else:  # Jika tipenya anjing
      self.dogs.append([animal, self.order])  # Simpan nama dan urutan masuknya
    
  def dequeueCat(self):  # Mengambil kucing tertua
    if len(self.cats) == 0:  # Jika antrean kucing kosong
      return None  # Kembalikan None
    else:  # Jika ada kucing
      return self.cats.pop(0)[0]  # Ambil dan kembalikan hanya nama kucingnya
  
  def dequeueDog(self):  # Mengambil anjing tertua
    if len(self.dogs) == 0:  # Jika antrean anjing kosong
      return None  # Kembalikan None
    else:  # Jika ada anjing
      return self.dogs.pop(0)[0]  # Ambil dan kembalikan hanya nama anjingnya
  
  def dequeueAny(self):  # Mengambil hewan yang paling lama di penampungan (bebas jenis)
    if len(self.cats) == 0:  # Jika tidak ada kucing
      return self.dequeueDog()  # Ambil anjing (jika ada)
    if len(self.dogs) == 0:  # Jika tidak ada anjing
      return self.dequeueCat()  # Ambil kucing (jika ada)
    
    # Bandingkan urutan masuk kucing tertua vs anjing tertua
    if self.cats[0][1] < self.dogs[0][1]:  # Jika kucing masuk lebih dulu
      return self.dequeueCat()  # Keluarkan kucing
    else:  # Jika anjing masuk lebih dulu
      return self.dequeueDog()  # Keluarkan anjing

customQueue = AnimalShelter()  # Membuat objek shelter
customQueue.enqueue('Cat1', 'Cat')  # Masuk urutan 1
customQueue.enqueue('Cat2', 'Cat')  # Masuk urutan 2
customQueue.enqueue('Dog1', 'Dog')  # Masuk urutan 3
customQueue.enqueue('Cat3', 'Cat')  # Masuk urutan 4
customQueue.enqueue('Dog2', 'Dog')  # Masuk urutan 5

print(f"Hewan tertua yang keluar: {customQueue.dequeueAny()}")  # Output: Cat1 (karena urutan 1)
print(f"Kucing tertua berikutnya: {customQueue.dequeueCat()}")  # Output: Cat2 (karena urutan 2)

# jawaban/output :
# Hewan tertua yang keluar: Cat1
# Kucing tertua berikutnya: Cat2