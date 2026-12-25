import math

# Menghitung akar kuadrat
angka = float(input("Masukkan angka untuk menghitung akar kuadrat: "))
hasil_akar = math.sqrt(angka)
print(f"Akar kuadrat dari {angka} adalah {hasil_akar}")

# Menghitung nilai sinus dari sudut dalam derajat
sudut_derajat = float(input("Masukkan sudut dalam derajat untuk menghitung nilai sinus: "))
sudut_radian = math.radians(sudut_derajat)  # Konversi derajat ke radian
hasil_sinus = math.sin(sudut_radian)
print(f"Nilai sinus dari {sudut_derajat} derajat adalah {hasil_sinus}")

# Menghitung faktorial dari sebuah angka
angka_faktorial = int(input("Masukkan angka untuk menghitung faktorial: "))
hasil_faktorial = math.factorial(angka_faktorial)
print(f"Faktorial dari {angka_faktorial} adalah {hasil_faktorial}")
