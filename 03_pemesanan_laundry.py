

print("=" * 45)
print("       MINI SISTEM PEMESANAN LAUNDRY")
print("=" * 45)

nama = input("Masukkan nama pelanggan: ")

total_belanja = 0
daftar_pesanan = []
lanjut = "y"

while lanjut == "y":

    print("\n========== MENU LAUNDRY ==========")
    print("1. Laundry Reguler  - Rp7.000/kg")
    print("2. Laundry Express  - Rp12.000/kg")
    print("3. Jasa Setrika     - Rp5.000/kg")
    print("==================================")

   
    pilihan = input("Pilih layanan (1/2/3): ")

    if pilihan == "1":
        layanan = "Laundry Reguler"
        harga = 7000

    elif pilihan == "2":
        layanan = "Laundry Express"
        harga = 12000

    elif pilihan == "3":
        layanan = "Jasa Setrika"
        harga = 5000

    else:
        print("Pilihan tidak tersedia!")
        continue


    berat = float(input("Masukkan berat pakaian (kg): "))

    if berat <= 0:
        print("Berat harus lebih dari 0 kg!")
        continue

   
    subtotal = berat * harga
    total_belanja += subtotal

    daftar_pesanan.append(
        [layanan, berat, harga, subtotal]
    )

    print("\nPesanan berhasil ditambahkan!")
    print("Layanan       :", layanan)
    print("Berat         :", berat, "kg")
    print("Subtotal      : Rp", format(subtotal, ",.0f"))

    lanjut = input("\nTambah pesanan lagi? (y/t): ").lower()


if total_belanja >= 100000:
    diskon = total_belanja * 0.10
else:
    diskon = 0

total_bayar = total_belanja - diskon

print("\n===================================")
print("          TOTAL PEMBAYARAN")
print("===================================")

print("Total Belanja : Rp", format(total_belanja, ",.0f"))
print("Diskon        : Rp", format(diskon, ",.0f"))
print("Total Bayar   : Rp", format(total_bayar, ",.0f"))

uang_bayar = float(input("\nMasukkan uang pembayaran: Rp "))

if uang_bayar >= total_bayar:

    kembalian = uang_bayar - total_bayar

    print("\n===================================")
    print("           STRUK LAUNDRY")
    print("===================================")
    print("Nama Pelanggan :", nama)
    print("-----------------------------------")
    print("RINCIAN PESANAN")

    for i, pesanan in enumerate(daftar_pesanan, start=1):
        print("\nPesanan ke-", i)
        print("Layanan   :", pesanan[0])
        print("Berat     :", pesanan[1], "kg")
        print("Harga/kg  : Rp", format(pesanan[2], ",.0f"))
        print("Subtotal  : Rp", format(pesanan[3], ",.0f"))

    print("-----------------------------------")
    print("Total Belanja : Rp", format(total_belanja, ",.0f"))
    print("Diskon        : Rp", format(diskon, ",.0f"))
    print("Total Bayar   : Rp", format(total_bayar, ",.0f"))
    print("Uang Bayar    : Rp", format(uang_bayar, ",.0f"))
    print("Kembalian     : Rp", format(kembalian, ",.0f"))
    print("-----------------------------------")
    print("       TERIMA KASIH")
    print("     TELAH MENGGUNAKAN")
    print("        JASA LAUNDRY")
    print("===================================")

else:
    kurang = total_bayar - uang_bayar

    print("\nPembayaran tidak mencukupi!")
    print("Kekurangan pembayaran: Rp", format(kurang, ",.0f"))
    print("Silakan lakukan pembayaran kembali.")
