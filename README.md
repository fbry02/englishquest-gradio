# EnglishQuest – Pilihan A (Gradio / Python)

Aplikasi belajar bahasa Inggris untuk siswa SMP dan SMA, dibuat dengan Python + Gradio.

## Isi folder
- `app.py` – aplikasi
- `requirements.txt` – daftar paket

## Jalankan di komputer sendiri
```bash
pip install -r requirements.txt
python app.py
```
Buka http://127.0.0.1:7860

## Deploy gratis di Render
1. Unggah folder ini ke repository GitHub (Public).
2. Di render.com: New → Web Service → pilih repository.
3. Isi pengaturan:
   - Runtime: Python 3
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python app.py`
   - Instance Type: Free
   - Environment Variable: `PYTHON_VERSION` = `3.11.9`
4. Klik Deploy.

Catatan: layanan gratis Render tidur setelah 15 menit tanpa pengunjung dan
butuh sekitar satu menit untuk bangun lagi. Progress siswa tersimpan di browser,
jadi tidak hilang.
