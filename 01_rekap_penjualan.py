print("=== PROGRAM REKAP PENJUALAN ===")
n = int(input("jumlah hari: "))

if n <= 0 :
    print("jumlah data harus lebih dari 0. ")
else:
    total_penjualan = 0
    jumlah_tercapai = 0
    jumlah_belum = 0
    rata_rata = 0
    
    for i in range(1, n + 1):
        penjualan = int(input(f"penjualan hari ke-{i}: "))
        total_penjualan += penjualan
        rata_rata = total_penjualan // n
        if penjualan >= 100000:
            print("status: target tercapai")
            jumlah_tercapai += 1
        else:
            print("Status Belum Tercapai")
            jumlah_belum += 1
print(" ")
print("=== REKAP PENJUALAN ===")
print(f"total penjualan: {total_penjualan}")
print(f"rata-rata penjualan: {rata_rata}")
print(f"jumlah hari tercapai: {jumlah_tercapai}")
print(f"jumlah hari belum tercapai: {jumlah_belum}")
print("Program selesai.")