# Soal 3 (Sedang) – Pemeriksa Keseimbangan Kurung

# Buatlah program yang memeriksa apakah suatu ekspresi memiliki pasangan kurung yang seimbang menggunakan Stack.

# Ketentuan:
# Periksa karakter: () {} []
# Jika semua pasangan kurung cocok → tampilkan "Valid"
# Jika tidak cocok → tampilkan "Tidak Valid"
# Contoh Input 1:
# {[(5+3)*2]}
# Output:
# Valid
# Contoh Input 2:
# [(5+2})
# Output:
# Tidak Valid
# Petunjuk:

# Gunakan stack untuk menyimpan simbol pembuka.

# Konsep yang diuji:
# Stack
# Matching symbol
# Algoritma parsing sederhana

def cek_kurung(ekspresi):
    stack = []
    
    pasangan = {
        ')': '(',
        ']': '[',
        '}': '{'
    }
    
    for karakter in ekspresi:
        
        if karakter in "({[":
            stack.append(karakter)
            
        elif karakter in ")}]":
            
            if len(stack) == 0:
                return False
                
            atas = stack.pop()
            
            if atas != pasangan[karakter]:
                return False
                
    return len(stack) == 0


ekspresi = input("Masukkan ekspresi: ")

if cek_kurung(ekspresi):
    print("Valid")
else:
    print("Tidak Valid")

# jawaban/output :

# contoh input 1:

# Masukkan ekspresi: {[(5+3)*2]}
# Valid

# contoh input 2:

# Masukkan ekspresi: [(5+2})
# Tidak Valid