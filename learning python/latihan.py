# soal nomer 1
nama_aset ="bitcoin" 
jumlah_koin = 40
harga_beli = 46800.80
total_modal = jumlah_koin * harga_beli
print(f"Modal untuk {nama_aset}: {total_modal}")
# soal nomer 2
watchlist = ["Bitcoin", "Ethereum", "Solana", "Cardano", "Polkadot"]
print(watchlist[0])
print (watchlist[-1])
# soal nomer 3
watchlist.append ("Avalanche")
print(len(watchlist))
# soal nomer 4
rasio_fibonacci = (0.382, 0.5, 0.618, 0.786)
tertinggi = 200
terendah = 100
level_1 = tertinggi - (tertinggi - terendah) * rasio_fibonacci[0]
print(level_1)
level_2 = tertinggi - (tertinggi -  terendah) * rasio_fibonacci[1]
print(level_2)
level_3 = tertinggi - (tertinggi - terendah) * rasio_fibonacci [2]
print(level_3)
level_4 = tertinggi - (tertinggi - terendah) * rasio_fibonacci [3]
print(level_4)
# soal nomer 5
sedang_ditahan = True
print(not sedang_ditahan)
print(type(sedang_ditahan))
# soal nomer 6
koin = ["Bitcoin", "Ethereum", "Solana"]
harga = [95000, 3400, 145.75]
posisi= koin.index ("Ethereum")
print(f"Harga Ethereum: {harga[posisi]}")
# soal nomer 7
a = 10
b = 20
a,b = b, a
print (a)
print (b)