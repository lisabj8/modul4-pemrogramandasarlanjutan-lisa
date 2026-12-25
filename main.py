import matematika
def minta_input(pesan):
    while True:
        try:
            nilai = float(input(pesan))
            return nilai
        except ValueError:
            print("Masukkan angka yang valid!")
def pilih_operasi():
    print("Pilih operasi:")
    print("1. Tambah")
    print("2. Kurang")
    print("3. Kali")
    print("4. Bagi")
    pilihan = input("Masukkan pilihan Anda (1/2/3/4): ")
    return pilihan
def hitung():
    operasi = pilih_operasi()
    angka1 = minta_input("Masukkan angka pertama: ")
    angka2 = minta_input("Masukkan angka kedua: ")
    if operasi == '1':
        hasil = matematika.tambah(angka1, angka2)
        print("Hasil penjumlahan:", hasil)
    elif operasi == '2':
        hasil = matematika.kurang(angka1, angka2)
        print("Hasil pengurangan:", hasil)
    elif operasi == '3':
        hasil = matematika.kali(angka1, angka2)
        print("Hasil perkalian:", hasil)
    elif operasi == '4':
        hasil = matematika.bagi(angka1, angka2)
        print("Hasil pembagian:", hasil)
    else:
        print("Pilihan tidak valid.")
hitung()
