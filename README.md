# Student Performance Data Mining Testbed

Dashboard analitik pendidikan berbasis web untuk alur data mining lengkap:
Overview, EDA, Preprocessing, Modeling, Evaluation, dan Education insights.
Seluruh perhitungan berjalan di browser (JavaScript), sedangkan Streamlit hanya
bertugas sebagai wadah supaya mudah dijalankan dan dipublikasikan.

## Struktur proyek

```
student-performance-testbed/
├── app.py                         # pembungkus Streamlit
├── requirements.txt
├── dashboard/
│   └── student-performance-dashboard.html   # dashboard (satu file, mandiri)
├── data/
│   ├── StudentsPerformance.csv
│   └── Student_performance_10k-selected-columns.csv
└── .streamlit/config.toml
```

## Menjalankan di komputer sendiri

Windows (cmd atau terminal VS Code):

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

macOS atau Linux:

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Aplikasi terbuka di http://localhost:8501. Jika perintah `streamlit` tidak dikenali,
gunakan `python -m streamlit run app.py`.

## Memakai data sendiri

Klik tombol Upload di sidebar dashboard lalu pilih file CSV. File diproses di browser
dan tidak dikirim ke server. Contoh dataset ada di folder `data/`.

## Publikasi lewat Streamlit Community Cloud

1. Push proyek ini ke repositori GitHub.
2. Buka https://share.streamlit.io lalu masuk dengan akun GitHub.
3. Pilih New app, tentukan repositori, branch `main`, dan Main file path `app.py`.
4. Klik Deploy.

## Catatan

- Font dimuat dari Google Fonts, jadi butuh koneksi internet agar tampilan optimal.
- Jika tampilan terpotong, ubah nilai `height` di `app.py`.
- Dashboard tidak menormalkan label kategori yang tidak konsisten (misalnya "Boy" dan "male").
  Rapikan label tersebut di CSV sebelum diunggah jika datanya kotor.
