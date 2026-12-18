# Ini adalah contoh program sederhana (teks dengan tanda pagar adalah komentar. 
# tidak dibaca oleh komputer)
#Aturan Penamaan Variabel di Python:
#Hanya boleh berisi huruf, angka, dan underscore (_).
#Tidak boleh diawali dengan angka (contoh: 1koin itu salah, koin1 itu benar).
#Tidak boleh ada spasi (gunakan underscore sebagai pemisah, misalnya harga_koin).
#Membedakan huruf besar dan kecil (case-sensitive). Umur dan umur dianggap sebagai 
# dua kotak yang berbeda.
# 1.tipe data dasar
aset = "Solana"             # Tipe data String
jumlah_koin = 10            # Tipe data Integer
harga_beli = 145.75         # Tipe data Float
sedang_ditahan = True       # Tipe data Boolean

# Menampilkan isi variabel ke layar
print("Nama Aset:", aset)
print("Jumlah:", jumlah_koin)
print("Harga Masuk:", harga_beli)
print("Masih Dipegang?", sedang_ditahan)
#Kalau kamu bingung suatu variabel itu tipe datanya apa, Python punya alat bernama type().
#Contoh: print(type(aset)) nanti akan memunculkan tulisan <class 'str'> yang artinya String.
#2. Struktur Data (Koleksi)
#Kalau sebelumnya Variabel ibarat satu kotak kecil yang hanya bisa diisi satu barang (satu nama, atau satu angka), 
# maka Struktur Data ibarat sebuah lemari atau rak yang bisa menyimpan banyak barang sekaligus di dalamnya, tapi cukup dipanggil dengan satu nama saja.
#Di Python, ada 4 jenis "lemari" yang paling sering digunakan, dan masing-masing punya sifat berbeda:
#List [ ... ] (Rak Fleksibel)
#Ini adalah lemari yang paling sering dipakai. Sifatnya berurutan dan isinya bisa diubah-ubah (ditambah, dihapus, atau diganti). Ciri khasnya menggunakan kurung siku [].
#Kapan dipakai: Saat kamu punya banyak data sejenis yang daftarnya bisa bertambah atau berkurang (seperti watchlist aset yang sedang dipantau).
#contoh
watchlist_aset = ["Bitcoin", "Ethereum", "Solana"]
# Kamu bisa menambahkan koin baru ke dalam lemari ini kapan saja

#B. Tuple ( ... ) (Brankas Permanen)
#ni mirip seperti List, sifatnya berurutan, tapi bedanya isinya dikunci mati (permanen) dan tidak bisa diubah setelah dibuat. 
# Ciri khasnya menggunakan kurung biasa ().
# Kapan dipakai: Saat menyimpan data mutlak yang tidak boleh berubah atau tidak sengaja  
# terhapus oleh program, seperti titik rasio tetap atau koordinat.
#contoh
rasio_fibonacci = (0.382, 0.5, 0.618, 0.786)
# Program akan error kalau kamu mencoba mengubah angka 0.618 di atas
#Struktur Data
#Kamu baru belajar 2 dari 4 "lemari".
#C. Dictionary { ... } (Lemari berlabel): menyimpan data berpasangan kunci: nilai.
posisi = {"aset": "Solana", "jumlah": 10, "harga_beli": 145.75}
print(posisi["aset"])        # Solana
posisi["jumlah"] = 15        # ubah nilai
#D. Set { ... } (Lemari tanpa duplikat): isinya unik dan tidak berurutan.
tag = {"defi", "layer1", "defi"}   # hasilnya {"defi", "layer1"}
#Cara memakai List: append(), remove(), indexing watchlist_aset[0], slicing [1:3].
#2. Operator
#Aritmatika: + - * / // % **
#Perbandingan: == != > < >= <=
#Logika: and, or, not
nilai_sekarang = jumlah_koin * 160.5
untung = nilai_sekarang - (jumlah_koin * harga_beli)
#3. Percabangan (if / elif / else)
#Program bisa mengambil keputusan.
if untung > 0:
    print("Profit")
elif untung == 0:
    print("Impas")
else:
    print("Rugi")
#Perhatikan indentasi (spasi di awal baris), karena di Python itu wajib.
#4.Perulangan (Loop)
for koin in watchlist_aset:
    print("Memantau:", koin)
saldo = 100
while saldo < 200:
    saldo = saldo * 1.1
#Pelajari juga range(), break, continue.
#5.Fungsi (def)
#Potongan kode yang bisa dipakai berulang.
def hitung_untung(jumlah, harga_beli, harga_sekarang):
    return jumlah * (harga_sekarang - harga_beli)
print(hitung_untung(10, 145.75, 160.5))
#Input dari Pengguna & Format String
nama = input("Nama aset: ")
print(f"Aset {nama} dengan harga {harga_beli:.2f}")   # f-string
#7. Penanganan Error
try:
    angka = float(input("Harga: "))
except ValueError:
    print("Input harus berupa angka")