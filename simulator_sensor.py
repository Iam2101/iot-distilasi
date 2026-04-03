import requests
import time
import random

# URL endpoint server Flask Anda (Lapisan 2)
# Jika dijalankan di laptop yang sama dengan server, gunakan localhost
SERVER_URL = 'http://127.0.0.1:5000/api/sensor'

print("=== SIMULATOR SENSOR DISTILASI BERJALAN ===")
print("Menekan CTRL+C untuk berhenti.\n")

while True:
    # 1. Buat data palsu (mock data) yang mendekati nilai realistis
    # Rentang angka disesuaikan dengan aturan (rules) di sistem pakar
    mock_data = {
        'suhu_prod': round(random.uniform(85.0, 115.0), 1), # Rentang: 85 - 115 C
        'suhu_cool': round(random.uniform(18.0, 38.0), 1),  # Rentang: 18 - 38 C
        'ph': round(random.uniform(4.5, 7.5), 2),           # Rentang: 4.5 - 7.5
        'tds': int(random.uniform(40, 520))                 # Rentang: 40 - 520 ppm
    }

    # 2. Kirim data ke Lapisan 2 via HTTP POST
    try:
        response = requests.post(SERVER_URL, json=mock_data)
        
        # Tampilkan status di terminal untuk memantau
        if response.status_code == 200:
            print(f"[SUCCESS] Data terkirim: {mock_data}")
            print(f"          Respon Server: {response.json()}\n")
        else:
            print(f"[WARNING] Server merespon dengan kode: {response.status_code}\n")
            
    except requests.exceptions.ConnectionError:
        print("[ERROR] Gagal terhubung ke server. Pastikan app.py (Lapisan 2) sudah berjalan!\n")

    # 3. Tunggu 5 detik sebelum mengirim data berikutnya (sesuai spesifikasi)
    time.sleep(5)