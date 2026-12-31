# Xray-Classification

## Ringkasan
Xray-Classification adalah proyek eksperimen klasifikasi citra rontgen dada ke empat kelas menggunakan CNN, transfer learning, dan Vision Transformer, dengan demo aplikasi Streamlit.

## Dataset
Dataset berasal dari [Kaggle: Chest X-Ray Dataset (4 Categories)](https://www.kaggle.com/datasets/pritpal2873/chest-x-ray-dataset-4-categories).

## Isi folder
- `Notebook-Eksperimen/` - notebook eksperimen dan analisis model; letakkan dataset lokal di `Notebook-Eksperimen/data/` (tidak ikut di-push).
- `data_test/` — data pengujian lokal (tidak ikut di-push).
- `Laporan-Eksperimen/` — laporan hasil eksperimen.
- `xray_app/` — aplikasi demo Streamlit beserta kode dan model yang diperlukan.

## Menjalankan demo
1. Pastikan Python 3.11 atau 3.12 terpasang.
2. Dari root proyek, jalankan:
   ```powershell
   cd xray_app
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   streamlit run app.py
   ```
   macOS/Linux: aktifkan environment dengan `source .venv/bin/activate`.
3. Buka http://localhost:8501.
