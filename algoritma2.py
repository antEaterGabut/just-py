hargaTelur = 26_000
uangIbu = 200_000
tarifAngkot = 3_500

print("""pengeluaran ibu hari ini""".upper(), "\n")

manySell = int(input("masukkan jumlah telur: "))

uangSisa = manySell * hargaTelur
tarifAngkotNow = tarifAngkot * 2

totalBelanja = uangSisa + tarifAngkotNow
sisaUangIbu = uangIbu - totalBelanja

print(f"sisa uang ibu {sisaUangIbu}")
