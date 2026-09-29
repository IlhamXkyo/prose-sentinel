# ProseSentinel

Perkakas baris perintah (CLI) dan pustaka Python untuk menganalisis dinamika ritme prosa, variasi panjang kalimat, dan kepatuhan konvensi editorial.

---

## 1. Apa Ini

ProseSentinel dirancang untuk membantu penulis dan penyunting naskah memahami variasi ritme baca tulisan mereka. Sistem ini menyajikan metrik deskriptif:
* **Variasi Panjang Kalimat (Burstiness CV)**: Mengukur sebaran kalimat pendek, sedang, dan panjang agar dinamika teks terlihat jelas.
* **Simetri Ritme (Cadence Symmetry & Uniform Runs)**: Menandai runtutan kalimat yang memiliki panjang seragam di rentang tertentu.
* **Monotoni Pembuka Kalimat**: Menemukan paragraf yang mengulang kata awal secara berlebihan.
* **Pembersihan Konvensi Tipografi**: Memeriksa dan memperbaiki tanda pisah (em dash, en dash) dan spasi ganda.

---

## 2. Apa BUKAN Ini

* **BUKAN Detektor Kecerdasan Buatan (AI)**: ProseSentinel tidak menentukan apakah sebuah teks ditulis manusia atau dihasilkan AI.
* **BUKAN Penentu Asal-Usul Kepengarangan (Provenance Engine)**: Alat ini tidak melacak hak cipta atau penulis asli.
* **BUKAN Alat Penilaian atau Pemberi Nilai (No Scoring)**: Alat ini tidak memberi nilai lulus atau gagal. Seluruh keluaran murni berupa metrik deskriptif dan deteksi pola stilometri.

Dokumentasi resmi batasan etika: lihat [DEFINITION.md](file:///C:/Users/ACER%20NITRO/.gemini/antigravity/scratch/prose-sentinel/DEFINITION.md).

---

## 3. Tingkat Keyakinan (Confidence Levels)

Estimasi stilometri dan variasi kalimat sangat bergantung pada ukuran sampel teks. ProseSentinel membagi tingkat keyakinan analisis ke dalam tiga tingkat:

* **LOW**: Kurang dari 6 kalimat atau kurang dari 150 kata. Estimasi varians tidak stabil secara statistik. Hasil harus dianggap sebagai indikasi awal, bukan kesimpulan.
* **MEDIUM**: 6 sampai 15 kalimat atau 150 sampai 500 kata. Hasil cukup stabil untuk analisis editorial naskah.
* **HIGH**: Minimal 15 kalimat dan minimal 500 kata. Hasil memadai untuk analisis stilometri komprehensif.

Untuk teks berukuran di bawah 500 kata, hasil analisis harus selalu diposisikan sebagai saran awal penyuntingan.

---

## 4. Instalasi

ProseSentinel murni berbasis pustaka standar Python (tanpa dependensi pihak ketiga). Membutuhkan Python 3.10 atau versi yang lebih baru.

```bash
git clone https://github.com/example/prose-sentinel.git
cd prose-sentinel
pip install -e .
```

Verifikasi instalasi:
```bash
sentinel -V
```

---

## 5. Penggunaan Cepat

### A. Melalui Baris Perintah (CLI)

Periksa file naskah:
```bash
sentinel naskah.txt
```

Mode ringkas (quiet) untuk scripting:
```bash
sentinel naskah.txt --quiet
# Output: naskah.txt: MEDIUM (CV: 0.35 - uniform)
```

Periksa beberapa file secara batch (menampilkan progress counter ke stderr):
```bash
sentinel "bab/*.md"
```

Perbaiki tanda pisah secara otomatis langsung di tempat:
```bash
sentinel naskah.txt --fix
```

Membaca dari STDIN dan menghasilkan JSON murni:
```bash
cat naskah.txt | sentinel --stdin --json
```

### B. Melalui API Python

```python
from sentinel import analyze, fix, report

# 1. Analisis teks
text = "Trotoar Braga basah. Kopi hitam menemaniku menatap pagi."
data = analyze(text)
print(f"Keyakinan: {data['confidence']}")
print(f"Burstiness CV: {data['metrics']['burstiness_cv']}")
print(f"Kategori CV: {data['metrics']['cv_description']}")

# 2. Perbaiki tanda pisah
raw = "Kalimat pertama (tanda pisah) klausa kedua."
cleaned = fix(raw)

# 3. Cetak laporan teks deskriptif
print(report(data))
```

---

## 6. Piping ke Pemroses JSON

Keluaran `--json` dijamin bersih dan siap dialirkan langsung ke pemroses JSON di berbagai sistem operasi.

### Unix / Linux / macOS (menggunakan `jq`):
```bash
sentinel naskah.txt --json | jq .metrics.burstiness_cv
```

### Windows PowerShell (bawaan, tanpa alat tambahan):
```powershell
sentinel naskah.txt --json | ConvertFrom-Json | Select-Object -ExpandProperty metrics
```

---

## 7. Contoh Keluaran Terminal

```text
File: bab1.md
Confidence: MEDIUM (165 words, 7 sentences)

Metrics:
- Words: 165
- Sentences: 7
- CV: 0.23 (very uniform)

Anomalies:
- Variasi panjang kalimat rendah (CV: 0.23 < 0.30)

Editorial:
- None

Note: Ukuran sampel moderat (165 kata, 7 kalimat).
```

---

## 8. Konfigurasi

Parameter analisis dapat disesuaikan lewat file `sentinel.toml` di direktori proyek atau melalui variabel lingkungan:

* `SENTINEL_EXP_CV_BENCHMARK`: Nilai acuan variasi kalimat (default: `0.30`).
* `SENTINEL_CONFIDENCE_HIGH_W`: Batas minimum kata untuk keyakinan tinggi (default: `500`).
* `SENTINEL_CONFIDENCE_MED_W`: Batas minimum kata untuk keyakinan sedang (default: `150`).

---

## 9. Lisensi

Lisensi MIT. Bebas digunakan, dimodifikasi, dan didistribusikan.
