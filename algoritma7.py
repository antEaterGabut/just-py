simbol = input("masukkan simbol: ")
banyak_simbol = int(input("masukkan jumlah: "))

for i in range(0, banyak_simbol):
    for j in range(0, i + 1):
        print(simbol, end=" ")
    print()