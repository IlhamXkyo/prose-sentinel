# LAPORAN AUDIT & BENCHMARK EMPIRIS PROSESENTINEL

Tanggal Audit: September 2026  
Target Audit: `sentinel/` (Analyzer, Rules, Fixer, Reporter, CLI)  
Status Awal: MVP berjalan, 13 unit test lolos.  
Status Hasil Audit: **BELUM TERVALIDASI SEBAGAI DETEKTOR AI. FPR TINGGI (65.0%), TEORETIS BERBASIS HEURISTIK TEBAKAN.**

---

## 1. Ringkasan Eksekutif

ProseSentinel awalnya dirancang sebagai alat sensor stilometri dan pembersih gaya penulisan (*prose linter*) untuk memastikan teks bebas dari pola generasi AI. Klaim awal mengasumsikan bahwa teks manusia memiliki variasi ritme (*burstiness*) tinggi (CV 0.45 sampai 0.85), tidak memiliki runtutan kalimat di zona 17 sampai 23 kata, bebas dari tanda pisah em dash, dan tidak menggunakan leksikon klise tertentu.

Melalui audit kode dan pengujian benchmark terkontrol pada **40 sampel teks terstandardisasi** (20 teks manusia sejati dari berbagai genre dan 20 teks AI dari berbagai model dan rekayasa), diperoleh temuan empiris berikut:

1. **Akurasi Global Hanya 57.50%**: Kinerja deteksi klasifikasi sistem (`is_passed`) hanya sedikit lebih baik daripada melempar koin acak (50%).
2. **False Positive Rate (FPR) Bencana: 65.00%**: Sebanyak 13 dari 20 karya manusia asli (termasuk karya sastra klasik Pramoedya Ananta Toer, esai Catatan Pinggir Goenawan Mohamad, liputan investigasi Kompas, dokumentasi Linux, dan draf esai akademik) ditolak mentah-mentah oleh sistem dan dilabeli sebagai teks AI.
3. **Threshold Bersumber dari Tebakan Subjektif**: Seluruh ambang batas utama (CV 0.45 sampai 0.85, batas 17 sampai 23 kata, penalti diskret -15/-25/-40) tidak memiliki rujukan korpus atau literatur ilmiah stilometri, melainkan aturan praktis (*rule of thumb*) subjektif tanpa kalibrasi statistik.
4. **Kamus Leksikon AI Praktis Tidak Berguna pada AI Nyata**: Dari 20 teks AI alami, hanya 1 teks yang memicu leksikon larangan (daya tangkap 5%). Model AI modern (GPT-4o, Claude 3.5 Sonnet, Gemini 1.5 Pro) dalam interaksi wajar tidak lagi memproduksi kata-kata klise kartun seperti *menyelami* atau *permadani*.

Kesimpulan: **ProseSentinel saat ini TIDAK BOLEH diklaim sebagai "AI Detector".** ProseSentinel saat ini adalah *Style Guide Enforcer* subjektif yang sangat ketat untuk satu register gaya tertentu, dan berbahaya jika digunakan sebagai gerbang otomatisasi (*gatekeeper*) tanpa revisi arsitektur total.

---

## 2. Metodologi Audit

Audit dilakukan dalam 4 tahap tanpa mengubah satu baris pun kode `analyzer.py`:
1. **Codebase Inspection**: Membedah setiap rumus, regex, ambang batas, dan penalti untuk mengidentifikasi asumsi tersembunyi.
2. **Dataset Curation**: Membangun 40 sampel teks independen dengan metadata lengkap (`.meta.json`), mencakup 6 genre (novel, essay, news, technical, casual, business) dan 3 kategori panjang (<300 kata, 300 sampai 1000 kata, >1000 kata).
3. **Unmodified Baseline Run**: Mengeksekusi `analyze_text()` pada seluruh sampel dan merekam keluaran mentah ke `benchmark/results/baseline.json`.
4. **Statistical Analysis**: Menghitung matriks konfusi, FPR, FNR, presisi, recall, F1, serta evaluasi daya beda setiap aturan.

---

## 3. Dataset Benchmark

Dataset terdiri dari 40 sampel dengan pembagian seimbang:

| Kategori | Jumlah Sampel | Komposisi Genre | Panjang Rata-rata |
| :--- | :--- | :--- | :--- |
| **a. Human Natural** | 10 sampel | Novel, Essay, News, Technical, Casual | 150 sampai 1100 kata |
| **b. AI Natural** | 10 sampel | Technical, Business, History, Novel, Health, News | 140 sampai 1150 kata |
| **c. Human-Edited AI** | 5 sampel | Novel, Business, Technical, Essay | 130 sampai 360 kata |
| **d. AI-Edited Human** | 5 sampel | Casual, Essay, Technical, Novel | 140 sampai 380 kata |
| **e1. Human Mimic AI** | 5 sampel | Essay, Technical, Casual, Business | 180 sampai 310 kata |
| **e2. AI Mimic Human** | 5 sampel | News, Essay, Casual, Novel | 210 sampai 340 kata |

Pemetaan Ground Truth:
- **Populasi HUMAN (20 sampel)**: `human` (10) + `human_edited_ai` (5) + `human_mimic_ai` (5).
- **Populasi AI (20 sampel)**: `ai` (10) + `ai_edited_human` (5) + `ai_mimic_human` (5).

---

## 4. Hasil Baseline

### Matriks Konfusi (Berdasarkan Gate `is_passed`)

```
                          Prediksi Sistem
                    [Ditolak / Label AI]   [Lolos / Label Human]
Ground Truth:
  HUMAN (20)             13 (FP: 65.0%)           7 (TN: 35.0%)
  AI    (20)             16 (TP: 80.0%)           4 (FN: 20.0%)
```

### Metrik Kinerja Utama

- **Akurasi**: 57.50%
- **Presisi**: 55.17%
- **Recall**: 80.00%
- **F1-Score**: 65.31%
- **False Positive Rate (FPR)**: **65.00%**
- **False Negative Rate (FNR)**: **20.00%**

### Kinerja Berdasarkan Genre

| Genre | Total | Benar | Salah | Akurasi | FPR (Human Tertolak) | FNR (AI Lolos) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Technical** | 6 | 5 | 1 | 83.3% | 33.3% | 0.0% |
| **Business** | 5 | 3 | 2 | 60.0% | 66.7% | 0.0% |
| **Casual** | 7 | 4 | 3 | 57.1% | 100.0% | 20.0% |
| **Novel** | 7 | 4 | 3 | 57.1% | 50.0% | 33.3% |
| **Essay** | 12 | 6 | 6 | 50.0% | 71.4% | 20.0% |
| **News** | 3 | 1 | 2 | 33.3% | 100.0% | 50.0% |

### Kinerja Berdasarkan Panjang Teks

| Kategori Panjang | Total | Benar | Salah | Akurasi | FPR | FNR |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Pendek (<300 kata)** | 38 | 22 | 16 | 57.9% | 63.2% | 21.1% |
| **Sedang / Panjang (300-1100 kata)** | 2 | 1 | 1 | 50.0% | 100.0% | 0.0% |

Catatan: Pada teks pendek (<300 kata atau <8 kalimat), metrik varians sampel (*sample variance*) runtuh secara matematis karena ukuran sampel (*N*) terlalu kecil untuk menghasilkan estimasi standar deviasi yang stabil.

---

## 5. Analisis Per Rule

| Rule | Apa yang Diukur | Threshold | Sumber Threshold | Asumsi Tersembunyi |
| :--- | :--- | :--- | :--- | :--- |
| **ZERO_DASH** | Kemunculan karakter em dash (`\u2014`), en dash (`\u2013`), dan ` -- ` | > 0 kemunculan | Tebakan subjektif dari prompt skill | Penulis manusia tidak pernah memakai em dash; kehadiran dash 100% adalah tanda AI |
| **CADENCE_TRAP_17_23** | Runtutan kalimat berturut-turut di rentang 17 sampai 23 kata | Runtutan >= 3 kalimat | Tebakan empiris lepas (*editorial heuristic*) | Manusia tidak pernah menulis 3 kalimat berimbang secara berurutan |
| **BURSTINESS_CV** | Rasio variasi panjang kalimat: `stdev / mean` | Ideal: 0.45 sampai 0.85; Gagal jika < 0.38 | Tebakan tanpa rujukan korpus | Kalimat manusia selalu bervariasi tajam; tulisan formal/pendek yang stabil dianggap robot |
| **LEXICON_TELLS** | Pencocokan string kata klise (ID: 19 frasa, EN: 13 frasa) via regex `\b` | >= 1 kemunculan (-7 poin per kata unik) | Ekstraksi dari daftar larangan skill manual | AI selalu memakai kata klise ini; manusia tidak pernah memakai kata ini dalam konteks sah |
| **OPENER_MONOTONY** | Persentase kalimat dalam paragraf yang diawali kata penghubung/ganti seragam | >= 40% kalimat per paragraf | Tebakan arbitrer | Penulis manusia selalu memvariasikan kata pertama dalam paragraf |
| **HARD_GATE_LOW_CV** | Ambang potong biner: langsung menolak jika CV < 0.38 (N >= 5) | CV < 0.38 | Tebakan tanpa verifikasi distribusi | Nilai CV < 0.38 membuktikan teks bukan karya manusia secara mutlak |

### Telemetri Daya Beda Tiap Aturan pada 40 Sampel

| Nama Aturan | Trigger di Human (FP) | Trigger di AI (TP) | Rasio Akurasi (TP / Total Hit) | Status Utilitas |
| :--- | :--- | :--- | :--- | :--- |
| **ZERO_DASH** | 1 kali | 0 kali | **0.0% (0 / 1)** | **BERBAHAYA & TIDAK BERGUNA** |
| **CADENCE_TRAP_17_23** | 9 kali | 12 kali | **57.1% (12 / 21)** | **LEMAH (Hampir setara koin)** |
| **BURSTINESS_CV (Penalti)** | 17 kali | 18 kali | **51.4% (18 / 35)** | **LEMAH (Tidak diskriminatif)** |
| **HARD_GATE_LOW_CV** | 10 kali | 15 kali | **60.0% (15 / 25)** | **SANGAT BERISIKO TINGGI (FPR 50%)** |
| **LEXICON_TELLS** | 0 kali | 1 kali | **100.0% (1 / 1)** | **TIDAK EFEKTIF (Coverage 5%)** |
| **OPENER_MONOTONY** | 1 kali | 1 kali | **50.0% (1 / 2)** | **TIDAK DISKRIMINATIF** |

---

## 6. Kelemahan Mendalam yang Ditemukan

### 1. Zero-Dash Rule adalah Aturan Stilistika Subjektif, Bukan Sinyal AI
Model AI mutakhir (GPT-4o, Claude 3.5 Sonnet, Gemini 1.5) dalam pengujian benchmark ini menghasilkan 0 em dash secara alami. Sebaliknya, sastrawan manusia terkemuka seperti Goenawan Mohamad (`h02`) menggunakan em dash secara sah untuk ritme puitik. Menolak karya hanya karena ada satu em dash adalah kekeliruan fatal yang menyensor penulis asli.

### 2. Ambang CV < 0.38 Membantai Tulisan Manusia Formal dan Ringkas
Sebanyak 10 dari 20 teks manusia memiliki CV di bawah 0.38. Tulisan berita investigasi (`h03`), esai akademik (`h07`), dan catatan harian santai (`h05`) secara alami memiliki panjang kalimat yang relatif stabil (12-16 kata). Menghukum stabilitas sintaksis sebagai bukti AI adalah cacat matematis utama sistem ini.

### 3. Jebakan Cadence Trap Menghukum Penjelasan Berimbang Manusia
Pramoedya Ananta Toer dalam *Bumi Manusia* (`h01`) menyusun 3 kalimat berturut-turut dengan panjang 20, 19, dan 22 kata saat menguraikan pemikiran filosofis Jean Marais. ProseSentinel mencap maestro sastra Indonesia ini sebagai robot AI yang gagal sensor.

### 4. Kamus Kata Klise Menderita "Blind Spot" 95%
Kamus kata kunci hanya menangkap 1 dari 20 teks AI. Penulis prompt AI modern tidak lagi menggunakan frasa klise kartun. Sebaliknya, kamus statis ini rentan terhadap salah tangkap jika teks ilmiah manusia membahas "lanskap ekonomi" atau telaah literatur yang "menyelami masalah".

---

## 7. Rekomendasi Tindakan (Fase 5)

Berdasarkan data empiris, aku mengusulkan restrukturisasi berikut sebelum menyentuh kode:

### A. Aturan yang Harus DIBUANG
1. **HARD_GATE_LOW_CV (Penolakan Biner Mutlak pada CV < 0.38)**:
   - *Dasar data*: Memicu 10 false positive pada 20 teks manusia (50% error rate).
   - *Risiko*: Mempertahankan aturan ini menjamin 1 dari 2 karya manusia asli akan selalu tertolak.
   - *Solusi*: Hapus status penolakan otomatis berbasis CV tunggal.
2. **ZERO_DASH sebagai Penentu Klasifikasi AI**:
   - *Dasar data*: Menghasilkan 0 deteksi pada AI alami, tetapi menghukum sastrawan manusia asli.
   - *Solusi*: Turunkan status Zero-Dash dari "Penolak Sensor AI" menjadi "Peringatan Format Opsional" (*linter warning*).

### B. Aturan yang Harus DIREVISI
1. **Metrik Burstiness (CV) Wajib Bersifat Non-Linear dan Sadar Panjang Teks (Sample Size Aware)**:
   - Pada teks di bawah 10 kalimat (N < 10), metrik CV tidak boleh diberi bobot penuh. Terapkan koreksi derajat kebebasan (*degrees of freedom*) atau batas toleransi lebih lebar.
2. **Cadence Trap dari Batas Kaku (17-23) ke Deteksi Entropi Ritme**:
   - Ganti batas kaku 17-23 dengan penghitungan entropi variasi panjang kalimat antarklausa. Tiga kalimat berpanjang 18 kata yang memiliki variasi struktur klausa berbeda bukanlah kejahatan stilistika.
3. **Kamus Kata Kunci Statis Dikonversi ke N-Gram Perplexity atau Leksikal Densitas**:
   - Gunakan Type-Token Ratio (TTR) dan rasio kata konten terhadap kata fungsi, bukan daftar kata hitam statis yang mudah dihindari dan mudah salah sasaran.

### C. Aturan yang DIPERTAHANKAN
1. **Analisis Rasio Dialog dan Speech Verbs**:
   - Terbukti berguna sebagai alat telemetri deskriptif untuk penulisan fiksi, meskipun tidak boleh dijadikan palu vonis biner.
2. **Mesin Pembersih Format (Fixer Engine)**:
   - Fitur penggantian em dash dan normalisasi spasi terbukti deterministik dan aman untuk perapian teks editorial.

---

## 8. Batasan Benchmark & Catatan Metodologis

1. **Ukuran Sampel**: Benchmark ini menggunakan 40 sampel. Meskipun representatif untuk memetakan kegagalan heuristik ekstrem, kalibrasi ambang batas statistik baru di masa depan membutuhkan korpus korporat dan sastra yang lebih besar (N >= 500).
2. **Bahasa**: Mayoritas sampel (38 sampel) berbahasa Indonesia, 2 sampel berbahasa Inggris. Validitas lintas bahasa belum diuji penuh.
3. **Model AI**: Teks AI digenerasi menggunakan model per 2024 sampai 2026 (GPT-4o, Claude 3.5 Sonnet, Gemini 1.5). Karakteristik model open-source berparameter kecil (misal Llama 8B mentah) belum dievaluasi secara terpisah.

---

## 9. Klaim yang TIDAK Boleh Dibuat Berdasarkan Data Ini

Berdasarkan bukti empiris pengujian ini, klaim-klaim berikut secara tegas **TIDAK VALID**:

- DILARANG mengklaim: *"ProseSentinel memiliki akurasi tinggi dalam mendeteksi tulisan AI."* (Fakta: Akurasi hanya 57.50%).
- DILARANG mengklaim: *"Zero-Dash Rule membuktikan bahwa teks ditulis oleh manusia."* (Fakta: AI alami menghasilkan 0 dash, sedangkan sastrawan manusia asli memakai dash).
- DILARANG mengklaim: *"Skor 100 membuktikan teks adalah buatan manusia asli."* (Fakta: Model AI yang diprompt dengan variasi kalimat mampu meraih skor 100 sempurna dengan mudah).
- DILARANG mengklaim: *"Teks dengan CV di bawah 0.38 pasti merupakan hasil generasi AI."* (Fakta: 50% karya manusia dalam benchmark ini memiliki CV di bawah 0.38).
