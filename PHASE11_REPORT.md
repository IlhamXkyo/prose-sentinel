# Laporan Fase 11: Transformasi Menuju Metrik Deskriptif Tanpa Skor

Dokumen ini mencatat keputusan arsitektural dan implementasi penghapusan skor absolut dari ProseSentinel, menggantikannya dengan penyajian metrik deskriptif yang transparan dan objektif.

---

## 1. Executive Summary

Fase 11 menandai perubahan paradigma mendasar dalam ProseSentinel: dari "pemberi nilai kepatuhan gaya" (skor 0 sampai 100) menjadi "alat bantu analitik stilometri dan linter editorial".

Evaluasi empiris pada Fase 10 menunjukkan bahwa angka tunggal "Score: X/100" rentan terhadap dua kegagalan struktural:
1. Menghukum konvensi sastra manusia yang sah (seperti majas anaphora, adegan laga staccato, dan naskah memoar) dengan pengurangan nilai yang kasar.
2. Memberikan rasa aman palsu pada teks monoton tertentu (seperti narasi 13 kata seragam) karena celah batas minimal kalimat atau variasi acak tanda baca.

Dengan membuang skor absolut dan flag `--strict`, ProseSentinel kini menyajikan data ritme apa adanya: koefisien variasi panjang kalimat (Burstiness CV) beserta kategorinya, daftar anomali struktural, temuan pelanggaran tipografi (tanda pisah dash dan spasi ganda), serta tingkat keyakinan berbasis ukuran sampel.

---

## 2. Alasan Buang Skor

1. **Ilusi Obyektivitas Nilai Tunggal**: Menilai keindahan atau kelayakan sebuah prosa sastra ke dalam skala angka 0 sampai 100 secara inheren problematis. Prosa liris, adegan aksi cepat, dan memoar memiliki dinamika ritme yang sengaja melawan norma rata-rata.
2. **Menghindari Perangkap Kucing-Kucingan Heuristik**: Mencoba memperbaiki skor dengan menambah pengecualian aturan baru (misalnya "abaikan kalimat pendek jika aksi", "longgarkan opener jika memoar") hanya akan memicu overfitting tanpa akhir dan membuat basis kode rapuh.
3. **Kesesuaian dengan Definisi Produk**: Sebagaimana ditegaskan dalam `DEFINITION.md`, ProseSentinel adalah perkakas editorial, bukan juri sastra dan bukan detektor kecerdasan buatan. Angka kelulusan memicu salah tafsir bahwa teks yang mendapat skor rendah adalah "tulisan AI yang buruk".

---

## 3. Format Output Baru

### A. Tampilan Terminal Human-Readable
Output terminal kini dirancang bersih, padat, dan informatif:

```text
File: test_jelek.md
Confidence: LOW (34 words, 11 sentences)

Metrics:
- Words: 34
- Sentences: 11
- CV: 0.27 (very uniform)

Anomalies:
- Variasi panjang kalimat rendah (CV: 0.27 < 0.30)
- Simetri ritme kaku: 1 runtutan kalimat dengan selisih panjang <= 2 kata
- Monotoni pembuka kalimat: 1 paragraf dengan >= 40% kata awal seragam

Editorial:
- None

Note: Ukuran sampel kecil (34 kata, 11 kalimat). Estimasi varians tidak stabil; inferensi stilometri lemah.
```

### B. Deskripsi Kategori Variasi (CV)
- **CV < 0.30**: `"very uniform"` (panjang kalimat sangat seragam, berisiko monoton)
- **CV 0.30 sampai 0.45**: `"uniform"` (pola panjang kalimat cukup teratur)
- **CV 0.45 sampai 0.85**: `"varied"` (ritme mengalir dinamis dan alami)
- **CV > 0.85**: `"highly varied"` (fluktuasi ekstrem antara kalimat pendek dan panjang)

### C. Skema JSON
Field `style_naturalness_score`, `is_passed`, `score`, dan `authenticity_score` telah dihapus sepenuhnya dari keluaran JSON. Struktur data kini berfokus pada metrik murni:

```json
{
  "file": "test_bagus.md",
  "confidence": "LOW",
  "confidence_reason": "Ukuran sampel kecil (32 kata, 4 kalimat). Estimasi varians tidak stabil; inferensi stilometri lemah.",
  "summary_verdict": "INSUFFICIENT_DATA (Confidence LOW: Sample size small)",
  "metrics": {
    "word_count": 32,
    "sentence_count": 4,
    "paragraph_count": 1,
    "mean_sentence_length": 8.0,
    "stdev_sentence_length": 4.24,
    "burstiness_cv": 0.53,
    "cv_description": "varied",
    "cadence_symmetry_runs": 0,
    "cadence_long_runs": 0,
    "lexical_tell_density_per_500": 0.0,
    "opener_repetition_ratio": 0.0,
    "dialogue_density_percent": 0.0,
    "distribution": {
      "short_under_10": 3,
      "balanced_10_16": 1,
      "trap_zone_17_23": 0,
      "flowing_24_27": 0,
      "long_28_plus": 0
    }
  },
  "style_anomalies": [],
  "editorial_violations": {
    "dash_count": 1,
    "double_spaces_count": 0,
    "is_zero_dash_compliant": false,
    "dashes": [
      {
        "line": 1,
        "rule": "EM_DASH",
        "matched": "—",
        "snippet": "Pagi itu hujan. Bukan hujan biasa — hujan yang membuat orang ingin tetap di tempat tidur."
      }
    ]
  }
}
```

---

## 4. Pembaruan SKILL.md

File `C:\Users\ACER NITRO\.gemini\config\plugins\sentinel\skills\sentinel\SKILL.md` telah disesuaikan:
- Menghapus contoh format skor (`Score: X/100`).
- Menyajikan petunjuk presentasi berbasis metrik deskriptif.
- Menjelaskan cara interpretasi kategori CV dan tingkat keyakinan.
- Melarang klaim kelulusan atau kegagalan naskah.

---

## 5. Pembaruan AGENTS.md

File `C:\Users\ACER NITRO\.gemini\config\plugins\sentinel\rules\AGENTS.md` telah disesuaikan:
- Menghapus aturan interpretasi skor.
- Menambahkan aturan ketat: agen dilarang membuat klaim kelulusan atau menghakimi mutu seni tulisan.
- Menetapkan instruksi penyajian metrik deskriptif secara ringkas.

---

## 6. Pembaruan Dokumentasi (README, CLI, API)

- **README.md**: Diberi penjelasan baru bahwa ProseSentinel adalah alat metrik deskriptif. Contoh CLI dan Python API diperbarui tanpa referensi skor.
- **docs/CLI.md**: Flag `--strict` dihapus dari tabel opsi dan panduan kode keluar disederhanakan (kode keluar 1 kini murni untuk galat operasional pembacaan file).
- **docs/API.md**: Struktur return value fungsi `analyze()` dan fungsi `report()` diperbarui sesuai format metrik deskriptif.

---

## 7. Hasil Pengujian Unit

Seluruh 42 tes unit di direktori `tests/` berhasil lolos tanpa kegagalan:
- `test_analyzer.py`: Menguji pemecahan paragraf, kalimat, pengawetan singkatan, deteksi simetri, linter tanda pisah editorial, deteksi leksikon, ekstraksi dialog, tingkat keyakinan, kategori `describe_cv`, dan skema JSON tanpa skor.
- `test_cli.py`: Menguji keluaran JSON, format metrik terminal, flag `--fix`, flag `--quiet` tanpa skor, progress counter pada STDERR, penekanan progress oleh `--quiet` dan `--json`, serta flag `--no-color`.
- `test_config.py`: Menguji konfigurasi default tanpa `pass_score_threshold`, override variabel lingkungan, dan penanganan tipe data tidak valid.
- `test_errors.py`: Menguji batas ukuran file, API publik pada teks kosong, pemrosesan STDIN via flag `--stdin`, serta penolakan argumen tidak dikenal dengan kode keluar 2.
- `test_fixer.py`: Menguji perbaikan otomatis tanda pisah dan normalisasi spasi ganda.

---

## 8. Ringkasan File yang Diubah

1. `sentinel/config.py`: Menghapus `pass_score_threshold` dan `SENTINEL_PASS_SCORE_THRESHOLD`.
2. `sentinel/reporter.py`: Mengimplementasikan `describe_cv()`, merombak `render_terminal_report()` ke format deskriptif baru, dan menghapus seluruh field skor dari `render_json_report()`.
3. `sentinel/cli.py`: Menghapus flag `--strict` dan memperbarui mode `--quiet` menjadi satu baris deskriptif tanpa skor.
4. `sentinel/analyzer.py`: Menghapus ketergantungan pada `settings.pass_score_threshold`, membersihkan kata "penalti" dari teks anomali, dan menyederhanakan vonis akhir.
5. `tests/test_analyzer.py`: Mengganti uji skor dengan uji metrik dan kategori CV.
6. `tests/test_cli.py`: Menghapus uji `--strict` dan menggantinya dengan uji format terminal deskriptif.
7. `tests/test_config.py`: Menghapus uji `pass_score_threshold`.
8. `tests/test_errors.py`: Memperbarui ekspektasi skema JSON tanpa field skor.
9. `README.md`, `docs/CLI.md`, `docs/API.md`: Sinkronisasi dokumentasi publik.
10. `plugins/sentinel/rules/AGENTS.md` & `plugins/sentinel/skills/sentinel/SKILL.md`: Sinkronisasi aturan dan skill di plugin Antigravity.

---

## 9. Keterbatasan yang Masih Ada (Remaining Weaknesses)

1. **Sampel Teks Pendek (< 150 kata)**: Deteksi stilometri pada teks pendek tetap memiliki tingkat keyakinan LOW. Estimasi varians pada 4 sampai 5 kalimat sangat sensitif terhadap fluktuasi alami. Oleh sebab itu, catatan peringatan (Note) pada laporan terminal sangat penting untuk selalu dipertahankan.
2. **Konteks Genre yang Beragam**: Deteksi simetri ritme pada kalimat staccato pendek tetap dapat memicu anomali pada adegan perkelahian atau dialog cepat. Namun, karena tidak ada skor angka yang dipotong, penyunting naskah kini dapat memperlakukan anomali tersebut sebagai informasi deskriptif biasa tanpa merasa naskahnya divonis buruk.
