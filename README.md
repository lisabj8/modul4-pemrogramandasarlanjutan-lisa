# Modul 4 — Modul dan Package Python

Kumpulan contoh dan latihan praktikum untuk belajar pemrograman dasar Python. Materi utama dalam folder ini adalah cara menggunakan modul dan package, baik yang tersedia bersama Python maupun yang dipasang secara terpisah.

## Tujuan pembelajaran

Setelah mempelajari contoh-contoh di sini, kamu diharapkan memahami:

- variabel dan tipe data dasar (`int`, `float`, `str`, dan `bool`);
- cara membuat fungsi dengan parameter dan mengembalikan hasil memakai `return`;
- cara mengimpor modul dan fungsi, termasuk penggunaan alias;
- perbedaan modul, package, standard library, dan library pihak ketiga;
- penggunaan modul `math` dan `datetime`;
- masukan pengguna, percabangan, perulangan, dan penanganan error sederhana;
- dasar mengirim HTTP GET request menggunakan library `requests`.

## Persiapan

Pastikan Python sudah terpasang. Buka terminal di folder ini untuk menjalankan contoh, misalnya:

```powershell
python main.py
```

Sebagian program meminta masukan melalui terminal. Untuk contoh request web, pasang dependency pihak ketiga `requests` terlebih dahulu:

```powershell
python -m pip install requests
```

Modul `math` dan `datetime` merupakan bagian dari standard library Python sehingga tidak perlu dipasang.

## Isi folder

| File/folder | Materi |
|---|---|
| `ContohTipeData.py` | Contoh variabel bertipe integer, float, string, dan boolean. |
| `matematika.py` | Modul buatan sendiri dengan fungsi tambah, kurang, kali, dan bagi. |
| `main.py` | Kalkulator interaktif yang mengimpor `matematika.py`; menggunakan input, fungsi, percabangan, perulangan, dan `try/except`. |
| `AliasingModul.py` | Mengimpor `matematika` dengan alias `m`. |
| `my_package/` | Contoh package Python. `modul1.py` berisi fungsi `halo()`, sedangkan `__init__.py` menandai folder package. |
| `main_package.py` | Mengimpor modul dari `my_package` dan menjalankan `halo()`. |
| `ImportModul_BuiltIn.py` | Contoh menghitung akar kuadrat menggunakan modul standard library `math`. |
| `PaketModulBawaan.py` | Contoh memakai `math.pi` serta tanggal dan waktu dari `datetime`. |
| `ImportModul_math.py` | Contoh fungsi `sqrt`, `pow`, `sin`, `cos`, dan `log10`. |
| `LatihanImportMath.py` | Latihan akar kuadrat, sinus, konversi derajat ke radian, dan faktorial dengan input pengguna. |
| `LatihanImportDateTime.py` | Menampilkan tanggal/waktu dan menghitung selisih hari menuju tanggal yang dimasukkan. |
| `expl.py` | Contoh pendekatan Newton–Raphson untuk menghitung akar kuadrat secara iteratif. |
| `InstalPaketPIP.py` | Contoh HTTP GET request ke GitHub API menggunakan `requests`. |
| `TestRequest.py` | Contoh GET request ke sebuah situs web, memeriksa status respons, dan menampilkan isi respons. |

## Konsep penting

### Modul dan package

Modul adalah file Python yang dapat digunakan dari file Python lain. Contohnya, `main.py` mengimpor `matematika.py` lalu memanggil fungsi seperti `matematika.tambah(...)`. Package adalah folder yang mengelompokkan modul; dalam project ini contohnya adalah `my_package`.

`import matematika as m` memberi nama alias `m`, sehingga fungsi di modul tersebut dapat dipanggil sebagai `m.tambah(...)`. Sementara itu, `from my_package import modul1` mengimpor modul tertentu dari package.

### Fungsi dan alur kalkulator

Fungsi dibuat dengan `def`. Parameter menerima nilai yang diberikan saat fungsi dipanggil, sedangkan `return` mengirim hasil kembali. Di `main.py`, `hitung()` memanggil `pilih_operasi()` untuk membaca pilihan, meminta dua angka melalui `minta_input()`, lalu menggunakan `if`/`elif` untuk memilih operasi.

`minta_input()` mencoba mengubah teks dari `input()` menjadi `float`. Jika teks bukan angka, `ValueError` ditangani dengan `try/except`, kemudian `while` mengulang permintaan sampai pengguna memasukkan angka yang valid.

### Modul matematika dan tanggal

Fungsi trigonometri seperti `math.sin()` dan `math.cos()` menerima sudut dalam radian. Gunakan `math.radians()` jika sudut yang dimiliki masih dalam derajat. `math.factorial()` menghitung faktorial bilangan bulat non-negatif.

Untuk tanggal, `datetime.date(tahun, bulan, hari)` membuat objek tanggal. Pengurangan dua objek tanggal menghasilkan selisih; properti `.days` memberikan jumlah harinya. Masukan yang bukan tanggal kalender valid akan menghasilkan `ValueError`.

### Newton–Raphson

`expl.py` memulai dengan tebakan akar, lalu memperbaiki tebakan berulang kali sampai kuadrat tebakan cukup dekat dengan angka yang dicari. Batas kedekatan ditentukan oleh `epsilon`. Contoh ini untuk angka positif; validasi angka nol dan angka negatif belum ditambahkan.

### HTTP request dan dependency

`requests.get(url, timeout=10)` mengirim HTTP GET ke alamat web dan menunggu paling lama 10 detik. `response.status_code` berisi status dari server, sedangkan `response.text` berisi isi respons. Koneksi dapat gagal karena masalah jaringan atau server; contoh-contoh tersebut menangani kegagalan request dengan `requests.RequestException`.

`requests` bukan modul bawaan Python. Instal dengan `python -m pip install requests` sebelum menjalankan `InstalPaketPIP.py` atau `TestRequest.py`. File `TestRequest.py` menampilkan isi halaman, yang dapat menghasilkan output cukup panjang.

## Urutan belajar yang disarankan

1. Mulai dari `ContohTipeData.py`.
2. Pelajari fungsi dalam `matematika.py`, lalu lihat cara penggunaannya di `AliasingModul.py`.
3. Jalankan `main.py` untuk mencoba input, percabangan, perulangan, dan penanganan error.
4. Pelajari `my_package/` dan `main_package.py` untuk memahami package.
5. Coba contoh `math` dan `datetime`.
6. Terakhir, pelajari `expl.py` dan contoh `requests`.

## Catatan menjalankan program

- Jalankan satu file pada satu waktu, dari terminal yang berada di folder project.
- File interaktif akan menunggu masukan pengguna.
- `math.sqrt()` tidak menerima angka negatif sebagai akar kuadrat real, dan `math.factorial()` tidak menerima bilangan negatif.
- `datetime.date()` memerlukan tanggal kalender yang valid.
- Kalkulator menangani pembagian dengan nol dengan menampilkan pesan dari fungsi `bagi()`.
- Contoh HTTP memerlukan koneksi internet; hasilnya bergantung pada ketersediaan layanan tujuan.
