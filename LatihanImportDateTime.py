import datetime

# Menampilkan tanggal dan waktu saat ini
waktu_sekarang = datetime.datetime.now()
print(f"Tanggal dan waktu saat ini: {waktu_sekarang}")

# Menampilkan hanya tanggal saat ini
tanggal_sekarang = waktu_sekarang.date()
print(f"Tanggal saat ini: {tanggal_sekarang}")

# Meminta input dari pengguna untuk tanggal masa depan
tahun = int(input("Masukkan tahun (misalnya 2025): "))
bulan = int(input("Masukkan bulan (1-12): "))
hari = int(input("Masukkan hari (1-31): "))

# Membuat objek tanggal masa depan berdasarkan input
tanggal_masa_depan = datetime.date(tahun, bulan, hari)

# Menghitung selisih hari antara tanggal saat ini dan tanggal masa depan
selisih_hari = tanggal_masa_depan - tanggal_sekarang
print(f"Selisih hari hingga {tanggal_masa_depan}: {selisih_hari.days} hari")
