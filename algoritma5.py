gajiPokok = 5_000_000
hargaPerProduk = 10_000

produkTerjual = int(input("masukkan banyak produk: "))
omset = produkTerjual * hargaPerProduk
if produkTerjual > 100:
    bonus = omset * 0.2
else:
    bonus = omset * 0.1

totalGaji = gajiPokok + bonus
print(f"gaji anda pada bulan ini {totalGaji}")
