import requests

try:
    # Mengirim request GET
    response = requests.get("https://sahamindonesia.id/", timeout=10)

    # Memeriksa status code
    if response.status_code == 200:
        print("Request berhasil!")
        print(response.text)
    else:
        print("Terjadi kesalahan:", response.status_code)
except requests.RequestException as e:
    print(f"Gagal melakukan request: {e}")
