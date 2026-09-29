# Laporan Audit Hit Rate Rule ProseSentinel (Fase 7A)

Laporan ini membedah performa dan frekuensi pemicuan (hit rate) dari setiap aturan di ProseSentinel pada benchmark 40 sampel hasil Fase 6.

Benchmark terdiri dari 4 kohort:
1. Core Human (10 sampel): teks asli manusia berbagai genre.
2. Core AI (10 sampel): teks mentah hasil generasi AI tanpa manipulasi gaya.
3. Hybrid (10 sampel): 5 teks AI disunting manusia, 5 teks manusia disunting AI.
4. Adversarial (10 sampel): 5 AI bergaya manusia, 5 manusia meniru format AI.

---

## 1. Tabel Hit Rate Rule

| Nama Rule | Total (40) | Core Human (10) | Core AI (10) | Hybrid (10) | Adversarial (10) | Status Evaluasi |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CV_LOW` (CV < 0.30) | 13/40 (32.5%) | 3/10 (30%) | 9/10 (90%) | 1/10 (10%) | 0/10 (0%) | Berguna, waspadai false penalty |
| `CV_BIMODAL` (CV > 1.15) | 1/40 (2.5%) | 0/10 (0%) | 0/10 (0%) | 0/10 (0%) | 1/10 (10%) | Sangat jarang aktif |
| `CADENCE_SYMMETRY` | 24/40 (60.0%) | 5/10 (50%) | 9/10 (90%) | 5/10 (50%) | 5/10 (50%) | Terlalu sensitif |
| `CADENCE_LONG_RUNS` | 20/40 (50.0%) | 4/10 (40%) | 10/10 (100%) | 5/10 (50%) | 1/10 (10%) | Berguna untuk ritme monoton |
| `LEXICAL_TELLS` | 1/40 (2.5%) | 0/10 (0%) | 0/10 (0%) | 1/10 (10%) | 0/10 (0%) | Tidak efektif |
| `OPENER_MONOTONY` | 2/40 (5.0%) | 1/10 (10%) | 1/10 (10%) | 0/10 (0%) | 0/10 (0%) | Jarang aktif |
| `EDITORIAL_DASH` | 1/40 (2.5%) | 1/10 (10%) | 0/10 (0%) | 0/10 (0%) | 0/10 (0%) | Linting murni (non-skor) |
| `EDITORIAL_DOUBLE_SPACES` | 0/40 (0.0%) | 0/10 (0%) | 0/10 (0%) | 0/10 (0%) | 0/10 (0%) | Tidak pernah aktif |

---

## 2. Analisis Per Rule

### A. `CV_LOW` (Variasi Panjang Kalimat Rendah)
* **Kriteria**: Coefficient of variation (CV) panjang kalimat di bawah 0.30 pada teks dengan minimal 6 kalimat.
* **Hasil**: Aktif pada 9 dari 10 sampel Core AI (90%), namun juga memicu pada 3 dari 10 sampel Core Human (30%).
* **Evaluasi**: Ini adalah sinyal stilometrik terkuat untuk mendeteksi keseragaman kalimat. Namun, 30% tulisan manusia bergenre eksposisi formal (artikel berita, opini akademis) memang cenderung memiliki struktur kalimat teratur. Rule ini berguna sebagai indikator ritme datar, tetapi berbahaya jika diklaim sebagai bukti otomatis bahwa teks dibuat oleh AI.

### B. `CV_BIMODAL` (Fluktuasi Ekstrem)
* **Kriteria**: CV panjang kalimat di atas 1.15.
* **Hasil**: Hanya aktif pada 1 dari 40 sampel (2.5%), yaitu pada sampel adversarial buatan AI yang secara sengaja mencampur kalimat 1 kata dengan kalimat 50 kata.
* **Evaluasi**: Sangat jarang memicu pada teks wajar. Fungsinya murni sebagai pengaman batas (boundary guard) terhadap teks anomali ekstrem.

### C. `CADENCE_SYMMETRY` (Runtutan Kalimat Simetris)
* **Kriteria**: Runtutan minimal 3 kalimat berurutan pada rentang 14 sampai 24 kata dengan selisih panjang maksimal 2 kata.
* **Hasil**: Memicu pada 60% teks secara keseluruhan: 9/10 AI, 5/10 Human, 5/10 Hybrid, 5/10 Adversarial.
* **Evaluasi**: Terlalu longgar dan terlalu sensitif. Sebanyak 50% penulis manusia profesional (sastra, esai panjang, laporan berita) memiliki 3 kalimat berurutan dengan panjang yang berdekatan. Rule ini menghasilkan terlalu banyak noise pada tulisan manusia berkualitas. Ambang batasnya perlu diperketat atau bobot penaltinya diturunkan.

### D. `CADENCE_LONG_RUNS` (Keseragaman Zona Menengah)
* **Kriteria**: Runtutan minimal 4 kalimat berurutan yang seluruhnya berada di rentang 15 sampai 23 kata.
* **Hasil**: Memicu pada 100% sampel Core AI (10/10) dan 40% Core Human (4/10).
* **Evaluasi**: Karakteristik utama teks AI mentah adalah kegemarannya menempatkan seluruh kalimat dalam zona aman (15 sampai 23 kata) tanpa jeda variasi. Menandai anomali ini sangat berguna untuk editor yang ingin memecah kebosanan ritme baca.

### E. `LEXICAL_TELLS` (Daftar Kata Klise AI)
* **Kriteria**: Pencocokan regex terhadap kata atau frasa klise (contoh: menyelami, menelisik, lanskap, permadani, komprehensif, delve, pivotal, dsb).
* **Hasil**: Hanya memicu pada 1 sampel dari 40 (2.5%), yaitu kata "komprehensif" pada sampel hybrid. Pada 10 sampel Core AI dan 10 sampel Adversarial, tidak ada satu pun leksikon yang terpicu.
* **Evaluasi**: Tidak efektif. Model bahasa modern (GPT-4o, Claude 3.5 Sonnet, Gemini 1.5 Pro) tidak lagi sering memuntahkan kata-kata klise tersebut tanpa dipancing. Mempertahankan daftar hitam statis memberi ilusi deteksi palsu dan mudah dilewati. Rule ini sebaiknya diturunkan menjadi saran leksikal sekunder, bukan penentu skor utama.

### F. `OPENER_MONOTONY` (Repetisi Pembuka Kalimat)
* **Kriteria**: Paragraf dengan minimal 4 kalimat di mana minimal 40% kalimat diawali oleh kata yang sama dari daftar kata sambung/penunjuk.
* **Hasil**: Memicu pada 2 sampel (1 Human, 1 AI).
* **Evaluasi**: Jarang aktif karena syarat paragraf minimal 4 kalimat membatasi evaluasi pada teks pendek. Namun sebagai alat editorial, masukan ini konkret bagi penulis yang sering mengulang "Selain itu", "Hal ini", atau "Dalam".

### G. `EDITORIAL_DASH` & `EDITORIAL_DOUBLE_SPACES`
* **Kriteria**: Deteksi tanda pisah (em dash, en dash) dan spasi ganda.
* **Hasil**: Dash memicu pada 1 sampel manusia (Goenawan Mohamad / Tempo) dan 0 sampel AI. Spasi ganda memicu 0 kali.
* **Evaluasi**: Pemisahan kedua rule ini dari skor stilometri pada Fase 6 terbukti tepat. Jika dimasukkan ke skor, rule dash justru memotong poin tulisan manusia berkualitas tinggi sementara teks AI yang patuh format lolos sempurna.

---

## 3. Klasifikasi Kategori Rule

### Rule Berguna (Hit Rate > 5% dan Memberi Insight Nyata)
1. `CV_LOW`: Mengukur variasi panjang kalimat secara matematis.
2. `CADENCE_LONG_RUNS`: Mengidentifikasi paragraf yang terjebak pada panjang kalimat seragam.
3. `OPENER_MONOTONY`: Berguna untuk editorial perbaikan kohesi paragraf.

### Rule Berbahaya (Human Hit > AI Hit jika Masuk Skor)
1. `EDITORIAL_DASH`: Menghukum gaya penulisan esai manusia berbobot. Wajib tetap di ranah editorial linting terpisah.

### Rule Terlalu Sensitif (False Positif Tinggi pada Manusia)
1. `CADENCE_SYMMETRY`: Terpicu pada 50% tulisan manusia. Syarat 3 kalimat selisih 2 kata terlalu mudah terpenuhi secara alami dalam prosa naratif atau laporan investigasi.

### Rule Tidak Berguna / Hampir Mati (Hit Rate <= 2.5%)
1. `LEXICAL_TELLS`: Hit rate 2.5% di benchmark. Tidak relevan untuk deteksi model AI modern.
2. `CV_BIMODAL`: Hit rate 2.5%, hanya menangkap kasus ekstrem artifisial.
3. `EDITORIAL_DOUBLE_SPACES`: 0% hit rate pada data bersih.

---

## 4. Rekomendasi Penyesuaian
1. Longgarkan atau kalibrasi ulang `CADENCE_SYMMETRY`: naikkan syarat panjang runtutan dari minimal 3 menjadi minimal 4 kalimat, atau perlebar rentang toleransi agar tidak menghukum tulisan manusia.
2. Turunkan bobot penalti `LEXICAL_TELLS` dan tempatkan sebagai informasi editorial gaya bahasa, bukan metrik anomali struktural.
3. Tetapkan bahwa metrik variasi kalimat (`CV_LOW` dan `CADENCE_LONG_RUNS`) adalah alat bantu editor untuk memperbaiki dinamika teks, bukan penentu apakah suatu teks dibuat manusia atau mesin.
