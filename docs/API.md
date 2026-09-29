# Referensi API Python ProseSentinel

Modul `sentinel` mengekspor tiga fungsi publik utama untuk integrasi langsung ke dalam aplikasi Python tanpa perlu memanggil CLI:
1. `analyze(text: str) -> dict`
2. `fix(text: str) -> str`
3. `report(data: dict, color: bool = False) -> str`

---

## 1. `analyze(text: str) -> dict`

Menganalisis teks prosa dan mengembalikan metrik stilometri, tingkat keyakinan, anomali ritme, serta kepatuhan konvensi editorial dalam bentuk dictionary standar.

### Signature
```python
def analyze(text: str) -> dict[str, any]:
```

### Parameter
* `text` (*str*): Teks mentah yang akan diperiksa. Menerima string kosong atau multi-paragraf.

### Return Value (*dict*)
Mengembalikan dictionary dengan struktur:
* `file` (*str*): Penanda sumber input (`"<string>"` atau nama file).
* `confidence` (*str*): Tingkat stabilitas inferensi (`"LOW"`, `"MEDIUM"`, `"HIGH"`).
* `confidence_reason` (*str*): Penjelasan berbasis jumlah kata dan kalimat.
* `summary_verdict` (*str*): Vonis status pemrosesan naskah.
* `metrics` (*dict*):
  * `word_count` (*int*): Total kata.
  * `sentence_count` (*int*): Total kalimat.
  * `paragraph_count` (*int*): Total paragraf.
  * `mean_sentence_length` (*float*): Rata-rata kata per kalimat.
  * `stdev_sentence_length` (*float*): Standar deviasi panjang kalimat.
  * `burstiness_cv` (*float*): Koefisien variasi panjang kalimat.
  * `cv_description` (*str*): Kategori deskriptif variasi ("very uniform", "uniform", "varied", "highly varied").
  * `cadence_symmetry_runs` (*int*): Jumlah runtutan kalimat dengan panjang simetris kaku.
  * `cadence_long_runs` (*int*): Jumlah runtutan kalimat di zona seragam menengah.
  * `distribution` (*dict*): Sebaran kalimat dalam lima pita panjang kata.
* `style_anomalies` (*list[str]*): Daftar penjelasan anomali ritme yang ditemukan.
* `editorial_violations` (*dict*):
  * `dash_count` (*int*): Jumlah tanda pisah terdeteksi.
  * `double_spaces_count` (*int*): Jumlah spasi ganda.
  * `is_zero_dash_compliant` (*bool*): Status kepatuhan gaya tanpa tanda pisah.

### Exception
* Tidak melempar exception pada string kosong atau input teks ekstrem. Jika string kosong diberikan, vonis bernilai `"EMPTY"` dengan total kata 0.
* Melempar `TypeError` jika argumen bukan bertipe string.

### Contoh Penggunaan
```python
from sentinel import analyze

sample_prose = """
Pagi itu Jalan Braga masih diselimuti kabut tipis sisa hujan semalam.
Trotoar batu abu-abu masih basah dan licin.
Secangkir kopi tubruk panas menemaniku menatap keramaian kota yang mulai bangkit.
"""

result = analyze(sample_prose)
print(f"Keyakinan: {result['confidence']}")
print(f"Burstiness CV: {result['metrics']['burstiness_cv']}")
print(f"Kategori CV: {result['metrics']['cv_description']}")
print(f"Anomali: {result['style_anomalies']}")
```

---

## 2. `fix(text: str) -> str`

Memperbaiki pelanggaran konvensi tipografi secara otomatis, meliputi penggantian tanda pisah (em dash, en dash, spaced double dash) dan pembersihan spasi ganda berturutan.

### Signature
```python
def fix(text: str) -> str:
```

### Parameter
* `text` (*str*): Teks mentah yang ingin diperbaiki.

### Return Value (*str*)
Mengembalikan string baru yang telah disesuaikan dengan konvensi editorial bersih (tanda pisah diubah menjadi koma, titik dua, atau kurung sesuai konteks klausul).

### Contoh Penggunaan
```python
from sentinel import fix

bad_typography = "Proses penulisan (tanda pisah) yang memakan waktu lama (tanda pisah) akhirnya teratur rapi."
cleaned = fix(bad_typography)
print(cleaned)
```

---

## 3. `report(data: dict, color: bool = False) -> str`

Mengubah dictionary hasil analisis menjadi laporan teks deskriptif yang siap dicetak ke terminal atau disimpan ke file log.

### Signature
```python
def report(data: dict, color: bool = False) -> str:
```

### Parameter
* `data` (*dict*): Dictionary yang dihasilkan oleh fungsi `analyze()`.
* `color` (*bool*, opsional): Jika `True`, menyisipkan kode ANSI pewarnaan terminal. Default bernilai `False`.

### Return Value (*str*)
String multibaris berisi ringkasan metrik deskriptif, daftar anomali, dan rincian editorial.

### Contoh Penggunaan
```python
from sentinel import analyze, report

data = analyze("Teks pengujian di sini.")
formatted_report = report(data, color=True)
print(formatted_report)
```
