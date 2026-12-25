# preposition
gajiPokok = 2_000_000
tunjangan = gajiPokok * 0.2

# penentuan gaji lembur
jamKerja = int(input("masukkan jumlah jam kerja: "))
kelebihanJam = jamKerja - 200
if kelebihanJam > 0:
    lembur = 2_000 * kelebihanJam
else:
    lembur = 0

# penentuan pajak
pajak = gajiPokok * 0.1
totalTambahan = tunjangan + lembur
gajiBersih = (totalTambahan + gajiPokok) - pajak

print(gajiBersih)
