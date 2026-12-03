stok = 0
jumlah_transaksi = 0
while True:
    print("Menu:")
    print("0. Keluar")
    print("1. Cek Stok")
    print("2. Tambah Stok")
    print("3. Kurangi Stok")
    
    pilihan = int(input("Pilih menu: "))
    if pilihan == 0:
        print("===Rekap Akhir ===")
        print(f"Total Stok: {stok} barang")
        print(f"Jumlah Transaksi: {jumlah_transaksi}")
        print("program selesai")
        break
    elif pilihan == 1:
        print(f"Stok saat ini: {stok} barang")
    elif pilihan == 2:
        jumlah = int(input("Masukkan jumlah stok yang ditambahkan: "))
        if jumlah < 0:
            print("Jumlah stok tidak boleh negatif.")
            continue
        else:
            stok += jumlah
            jumlah_transaksi += 1
            
    elif pilihan == 3:
        jumlah = int(input("Masukkan jumlah stok yang dikurangi: "))
        if jumlah < 0:
            print("Jumlah stok tidak boleh negatif.")
            continue
        elif jumlah > stok:
            print("Stok tidak mencukupi.")
            continue
        else:
            stok -= jumlah
            jumlah_transaksi += 1
    else:
        print("Pilihan tidak tersedia.")