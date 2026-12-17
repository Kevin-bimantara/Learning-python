# nomer 1
posisi = {"aset": "Ethereum", "jumlah": 8, "harga_beli": 3400}
print(f"aset:{posisi['aset']}")
print(f"jumlah:{posisi['jumlah']}")
print(f"harga_beli:{posisi['harga_beli']}")
# nomer 2
total = posisi ["jumlah"] * posisi ["harga_beli"]
posisi ["total_modal"] = total
print (posisi)
# nomer 3
transaksi = ["BTC", "ETH", "BTC", "SOL", "ETH", "BTC"]
unik = set (transaksi)
print(f"Jumlah koin unik: {len(unik)}")
print("SOL" in unik)    # True
print("XRP" in unik)    # False
print("grm" in unik)    # False
