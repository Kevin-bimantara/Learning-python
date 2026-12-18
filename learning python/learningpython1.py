# catatan kecil
#           Kurung	Berurutan	Bisa diubah	 Duplikat
#   List	[ ]	        ya	        ya	        boleh
#   Tuple	( )	        ya	        tidak	    boleh
#   Dict   {key: value}  ya	         ya	        key harus unik
#   Set	    { }	        tidak	     ya	        tidak boleh
#note : Hati-hati: {} kosong itu dictionary, bukan set. Set kosong ditulis set().

#Operator Aritmatika
a = 10
b = 3
print(a + b)    # 13  tambah
print(a - b)    # 7   kurang
print(a * b)    # 30  kali
print(a / b)    # 3.3333333333333335  bagi (hasil selalu float)
print(a // b)   # 3   bagi, dibulatkan ke bawah
print(a % b)    # 1   sisa bagi
print(a ** b)   # 1000  pangkat
#Perbandingan (hasilnya selalu True atau False)
harga = 150
print(harga > 100 and harga < 200)   # True  (dua-duanya harus benar)
print(harga > 200 or harga < 160)    # True  (salah satu benar sudah cukup)
print(not harga > 100)               # False (membalik)
#Hati-hati: = untuk menyimpan nilai, == untuk membandingkan. Ini salah satu yang tadi kamu coba di Soal 7 (a+a=b).
#Logika
harga = 150
print(harga > 100 and harga < 200)   # True  (dua-duanya harus benar)
print(harga > 200 or harga < 160)    # True  (salah satu benar sudah cukup)
print(not harga > 100)               # False (membalik)
#if / elif / else
#Program mengambil keputusan berdasarkan kondisi.
harga_beli = 145.75
harga_sekarang = 160.5
if harga_sekarang > harga_beli:
    print("Profit")
elif harga_sekarang == harga_beli:
    print("Impas")
else:
    print("Rugi")
# profit 
#Cara kerjanya:
#Python mengecek if dulu. Kalau True, jalankan blok itu, lalu lewati sisanya.
#Kalau False, cek elif.
#Kalau semua False, jalankan else.
#Aturan penting
#Setelah if, elif, dan else wajib ada titik dua :.
#Isi blok wajib menjorok (indentasi), biasanya 4 spasi (atau tekan Tab di VS Code). Salah indentasi menyebabkan IndentationError.
#elif dan else boleh tidak ada. if sendirian juga sah.