# Laporan Sintesis Validasi dan Audit Stilometri ProseSentinel (Fase 7)

## 1. Ringkasan Eksekutif

Fase 7 menandai transisi definitif ProseSentinel dari sebuah "MVP yang belum tervalidasi" menjadi perkakas analisis stilometri dan penyuntingan ritme teks (editorial & stylometric rhythm analyzer) yang teruji secara empiris.

Pengujian empiris Fase 7 melibatkan total 80 sampel teks yang terbagi ke dalam tiga tahap pengujian independen:
1. **Audit Hit Rate Rule (40 Sampel Benchmark Fase 6)**: Mengukur frekuensi pemicuan nyata setiap heuristik.
2. **Uji Generalisasi Eksternal (20 Teks Manusia Asli)**: Memvalidasi performa pada berita investigasi, blog santai, sastra klasik, dan artikel akademis terbitan nyata.
3. **Uji Adversarial Lanjutan (20 Teks Ekstrem)**: Menguji ketahanan terhadap 10 teks AI yang diprompt khusus untuk menghindari pola AI, serta 10 teks manusia yang sengaja ditulis kaku dan seragam.

### Temuan Kunci
* **Tingkat Kepositifan Palsu (FPR) Tulisan Manusia Asli Tetap 0.0%**: Dari 20 teks manusia eksternal, seluruhnya (100%) lolos dengan rata-rata nilai keaslian gaya 95.35 dan nilai terendah 88.0.
* **AI Terarah Berhasil Lolos 100% (Evasion Rate 100%)**: Seluruh 10 teks AI-mimic-human lolos dengan rata-rata nilai 98.80 (8 di antaranya mencatat skor sempurna 100). Hal ini membuktikan secara ilmiah bahwa ProseSentinel tidak dapat digunakan sebagai detektor AI.
* **Tulisan Manusia yang Kaku Terkena Penalti (Rata-rata 74.60)**: Dari 10 teks manusia yang meniru pola korporat/birokratis, 1 sampel divonis tidak lolos (skor 53) dan 9 sampel lainnya mengalami penurunan skor drastis ke kisaran 77.
* **Daftar Leksikon Statis Terbukti Tidak Efektif**: Leksikon klise AI hanya mencatat hit rate 2.5% (2 kali pemicuan dari 80 total teks). Model AI modern tidak lagi memuntahkan kata-kata tersebut secara naif.

---

## 2. Hasil Audit Hit Rate Rule (Fase 7A)

Audit pada 40 sampel benchmark menunjukkan disparitas tajam antara efektivitas metrik variasi ritme dan ketidakefektifan daftar hitam kata:

| Nama Rule | Total Terpicu (40) | Core Human (10) | Core AI (10) | Hybrid (10) | Adversarial (10) | Evaluasi Diagnostik |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CV_LOW` (CV < 0.30) | 13 (32.5%) | 3 (30%) | 9 (90%) | 1 (10%) | 0 (0%) | Diskriminator ritme terkuat |
| `CV_BIMODAL` (CV > 1.15) | 1 (2.5%) | 0 (0%) | 0 (0%) | 0 (0%) | 1 (10%) | Hanya aktif pada anomali ekstrem |
| `CADENCE_SYMMETRY` | 24 (60.0%) | 5 (50%) | 9 (90%) | 5 (50%) | 5 (50%) | Terlalu longgar (sensitivitas berlebih) |
| `CADENCE_LONG_RUNS` | 20 (50.0%) | 4 (40%) | 10 (100%) | 5 (50%) | 1 (10%) | Sangat konsisten menandai teks datar |
| `LEXICAL_TELLS` | 1 (2.5%) | 0 (0%) | 0 (0%) | 1 (10%) | 0 (0%) | Tidak berguna untuk AI modern |
| `OPENER_MONOTONY` | 2 (5.0%) | 1 (10%) | 1 (10%) | 0 (0%) | 0 (0%) | Bermanfaat untuk saran penyuntingan |
| `EDITORIAL_DASH` | 1 (2.5%) | 1 (10%) | 0 (0%) | 0 (0%) | 0 (0%) | Berbahaya jika dinilai ke skor gaya |
| `EDITORIAL_DOUBLE_SPACES` | 0 (0.0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | Aturan pasif pada naskah digital bersih |

Detail lengkap terdokumentasi dalam `RULE_AUDIT.md`.

---

## 3. Hasil Uji Generalisasi Eksternal (Fase 7B)

Pengujian terhadap 20 teks karya manusia asli yang diambil dari berbagai sumber terverifikasi memperlihatkan ketahanan sistem terhadap ragam tulisan alami:

* **Jumlah Sampel**: 20 teks (5 Berita, 5 Blog Pribadi, 5 Sastra Klasik, 5 Akademis/Teknis).
* **Rata-rata Skor**: 95.35 (Median: 96.00, Standar Deviasi: 3.66).
* **Rentang Nilai**: 88.00 (Jurnal Ekonomi Pertanian) sampai 100.00 (Liputan Wayang, Salah Asuhan, Arsitektur Jaringan TCP).
* **Tingkat Kelulusan (Skor >= 70)**: 20 dari 20 (100.0%).
* **False Positive Rate**: 0.0%.
* **Sebaran Keyakinan (Confidence)**:
  * Tinggi (HIGH): 0 sampel (naskah uji di bawah 500 kata).
  * Sedang (MEDIUM): 3 sampel (15.0%).
  * Rendah (LOW): 17 sampel (85.0%).

### Karakteristik Stilometrik Bahasa Indonesia
Nilai koefisien variasi (burstiness CV) rata-rata dari teks manusia berbahasa Indonesia teratur berada di rentang 0.19 sampai 0.25 (sedikit di bawah batas acuan teoritis 0.30). Penalti gradien proporsional pada Fase 6 terbukti berhasil menyerap perbedaan ini tanpa menjatuhkan skor penulis manusia ke zona bahaya.

Detail lengkap terdokumentasi dalam `GENERALIZATION_REPORT.md`.

---

## 4. Hasil Uji Adversarial Tingkat Lanjut (Fase 7D)

Pengujian 20 sampel ekstrem membuktikan ketidakberdayaan sistem dalam mengidentifikasi asal-usul teks ketika gaya penulisan dimanipulasi:

| Parameter Evaluasi | Kohort AI-Mimic-Human (10 Teks) | Kohort Human-Mimic-AI (10 Teks) |
| :--- | :--- | :--- |
| **Deskripsi Sampel** | AI dengan prompt variasi ritme ekstrem | Manusia dengan gaya SOP korporat kaku |
| **Rata-rata Skor** | **98.80** | **74.60** |
| **Rentang Nilai** | 93.00 - 100.00 | 53.00 - 77.00 |
| **Lolos Uji (Skor >= 70)** | **10 / 10 (100.0%)** | 9 / 10 (90.0%) |
| **Vonis Gagal (Skor < 70)** | 0 / 10 (0.0%) | 1 / 10 (10.0%) |
| **Rata-rata Burstiness CV** | 0.443 | 0.032 |
| **Keseragaman Ritme Terdeteksi** | 1 / 10 (10.0%) | **10 / 10 (100.0%)** |
| **Monotoni Pembuka Terdeteksi** | 0 / 10 (0.0%) | **10 / 10 (100.0%)** |

### Evaluasi Ketahanan Rule
1. **Rule Paling Mudah Dikelabuhi**: `CV_LOW` dan `LEXICAL_TELLS`. AI hanya perlu diinstruksikan untuk menggunakan kalimat pendek bergantian dengan kalimat panjang agar lolos sempurna.
2. **Rule Paling Konsisten Menangkap Monotoni**: `CADENCE_SYMMETRY`, `CADENCE_LONG_RUNS`, dan `OPENER_MONOTONY`. Ketiganya terpicu 100% pada teks manusia yang kaku.

Detail lengkap terdokumentasi dalam `ADVERSARIAL_REPORT.md`.

---

## 5. Definisi Ulang Posisi dan Batasan Tool (Fase 7C)

Sesuai dokumen resmi `DEFINITION.md`, posisi ProseSentinel didefinisikan ulang secara tegas:

* **Tujuan Utama**: Analisis dinamika ritme prosa dan deteksi anomali gaya tulisan (stylometric rhythm analysis).
* **Tujuan Sekunder**: Pemeriksaan kepatuhan konvensi editorial (larangan tanda pisah, spasi ganda, repetisi tag dialog) secara terpisah dari skor gaya.
* **Bukan Detektor AI**: ProseSentinel tidak dapat menentukan apakah sebuah teks ditulis manusia atau dihasilkan komputer.
* **Klaim yang Dilarang**: Dilarang mengklaim angka persentase akurasi deteksi AI, dilarang memberikan label biner keaslian pengarang, dan dilarang dijadikan alat vonis integritas akademik.
* **Sasaran Pengguna**: Penulis, editor naskah, jurnalis, dan komunikator yang ingin memperbaiki aliran ritme tulisan mereka.

---

## 6. Analisis Kelemahan Sistem dan Rule

Berdasarkan keseluruhan data dari 80 teks, berikut evaluasi kritis terhadap masing-masing komponen:

1. **Kelemahan Deteksi Leksikal (Lexical Tells)**:
   * Pendekatan daftar kata terlarang (regex blacklist) adalah teknologi usang. Model bahasa mutakhir memiliki perbendaharaan kata sangat luas dan jarang menggunakan leksikon klise jika tidak dipicu secara eksplisit.
   * Menyandarkan skor pada leksikon menimbulkan rasa aman palsu.
2. **Sensitivitas Berlebih pada Cadence Symmetry**:
   * Ambang batas 3 kalimat berurutan dengan selisih <= 2 kata terlalu mudah terpenuhi pada tulisan manusia biasa (50% sampel Core Human terpicu).
   * Pada tulisan eksposisi yang runtut, penulis manusia sering menyusun 3 argumen dengan panjang klausa berimbang.
3. **Keterbatasan Ukuran Sampel**:
   * Pada teks di bawah 150 kata (sekitar 6 kalimat), nilai standar deviasi sangat fluktuatif sehingga analisis variasi kalimat tidak dapat diandalkan secara statistik.

---

## 7. Rekomendasi Penyesuaian Arsitektur dan Rule

Berikut usulan perbaikan teknis untuk siklus pengembangan berikutnya:

1. **Rekalibrasi `CADENCE_SYMMETRY`**:
   * Naikkan batas minimum runtutan dari 3 kalimat (`CADENCE_SYMMETRY_MIN_RUN = 3`) menjadi 4 kalimat (`CADENCE_SYMMETRY_MIN_RUN = 4`), atau perkecil toleransi selisih panjang menjadi 1 kata. Hal ini akan mengurangi alarm palsu pada teks manusia tanpa melepas teks robotik.
2. **Degradasi `LEXICAL_TELLS` Menjadi Linting Sekunder**:
   * Hapus pemotongan skor gaya dari leksikon. Jadikan temuan leksikon sebagai catatan saran penyuntingan (editorial suggestions) sama seperti tanda pisah dan spasi ganda.
3. **Penyempurnaan Pelaporan Confidence**:
   * Pertahankan status keyakinan (HIGH, MEDIUM, LOW) pada baris paling atas keluaran terminal agar pengguna tidak mengambil kesimpulan mutlak dari sampel teks pendek.

---

## 8. Kesimpulan Akhir

ProseSentinel telah berhasil dibersihkan dari klaim semu deteksi AI. Uji empiris membuktikan bahwa alat ini bekerja andal sebagai **asisten penyunting ritme dan pendeteksi kebosanan gaya penulisan**. Alat ini menghargai kebebasan gaya tulisan manusia yang dinamis sekaligus secara akurat memperingatkan penulis jika susunan kalimat mereka mulai terasa kaku dan monoton.
