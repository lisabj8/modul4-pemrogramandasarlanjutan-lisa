def akar_kuadrat(x):
  """Hitung akar kuadrat dari x menggunakan metode Newton-Raphson"""
  epsilon = 0.00001  # Tingkat akurasi
  guess = x/2.0
  while abs(guess*guess - x) >= epsilon:
    guess = guess - (((guess**2) - x) / (2*guess))
  return guess

# Contoh penggunaan
print("Akar kuadrat dari 16 adalah:", akar_kuadrat(16))
