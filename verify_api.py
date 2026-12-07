import requests
import json

# Ganti URL ini dengan link Ngrok kamu jika ingin tes online
URL = "http://127.0.0.1:8000/predict"
API_KEY = "rahasia-bank-123"

headers = {
    "x-api-key": API_KEY,
    "Content-Type": "application/json"
}

# 31 fitur dummy (angka 0)
payload = {
    "features": [0] * 31 
}

print(f"Mengirim request ke {URL}...")
response = requests.post(URL, headers=headers, json=payload)

if response.status_code == 200:
    print("✅ API Berhasil Dijalankan!")
    print("Response:")
    print(json.dumps(response.json(), indent=4))
else:
    print(f"❌ Gagal. Status Code: {response.status_code}")
    print(response.text)
