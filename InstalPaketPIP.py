import requests

try:
    response = requests.get("https://api.github.com", timeout=10)
    print(response.status_code)  # Output: 200
except requests.RequestException as e:
    print(f"Gagal melakukan request: {e}")
