# Laporan Uji Generalisasi ProseSentinel (Fase 7B)

Laporan ini menyajikan hasil pengujian ProseSentinel terhadap 20 teks nyata eksternal dari sumber terverifikasi. Seluruh teks berasal dari publikasi manusia asli (bukan hasil generasi kecerdasan buatan) dan belum pernah dilihat oleh sistem sebelumnya.

Pengujian ini bertujuan untuk mengukur:
1. Distribusi skor keaslian gaya (style naturalness score).
2. Tingkat kepositifan palsu (False Positive Rate) pada ambang batas skor 70.
3. Sebaran tingkat keyakinan (confidence levels) berdasarkan ukuran sampel.
4. Validitas anomali gaya yang terdeteksi pada berbagai genre tulisan.

---

## 1. Ringkasan Statistik

| Metrik | Nilai | Catatan |
| :--- | :--- | :--- |
| **Total Sampel** | 20 teks | 5 Berita, 5 Blog Pribadi, 5 Sastra Klasik, 5 Akademis |
| **Rata-rata Skor (Mean)** | 95.35 | Menunjukkan toleransi yang sehat terhadap prosa manusia |
| **Median Skor** | 96.00 | Distribusi simetris dan stabil di zona aman |
| **Skor Minimum** | 88.00 | Sampel akademis (Jurnal Ekonomi Pertanian) |
| **Skor Maksimum** | 100.00 | Dicapai oleh 4 sampel (Berita Wayang, Novel Salah Asuhan, dsb.) |
| **Standar Deviasi** | 3.66 | Variasi skor sangat rapat dan konsisten |
| **Teks Lolos (Skor >= 70)**| 20 / 20 (100%) | Nol teks manusia yang salah divonis gagal |
| **False Positive Rate** | **0.0%** | Memenuhi target keandalan linier sistem |

---

## 2. Sebaran Tingkat Keyakinan (Confidence)

* **Tinggi (HIGH)**: 0 sampel (0.0%). Syarat: minimal 500 kata dan 15 kalimat.
* **Sedang (MEDIUM)**: 3 sampel (15.0%). Syarat: minimal 150 kata dan 6 kalimat.
* **Rendah (LOW)**: 17 sampel (85.0%). Ukuran sampel di bawah 150 kata atau di bawah 6 kalimat.

### Analisis Keyakinan
Hasil ini membuktikan bahwa mekanisme transparansi keyakinan sampel bekerja sesuai desain. Pada kutipan teks berukuran 100 sampai 180 kata, ProseSentinel secara jujur menandai bahwa estimasi variansi stilometrik masih bersifat tentatif dan belum cukup kokoh untuk menarik kesimpulan mutlak.

---

## 3. Hasil per Genre Tulisan

### A. Berita dan Investigasi (5 Sampel)
* **Rata-rata Skor**: 96.2 (Min: 94, Max: 100)
* **Rata-rata CV**: 0.245
* **Karakteristik**: Prosa berita Indonesia yang disunting redaksi profesional memiliki variasi kalimat teratur (16 sampai 24 kata per kalimat). Tidak ditemukan anomali ritme simetris yang parah.

### B. Blog Pribadi dan Esai Lepas (5 Sampel)
* **Rata-rata Skor**: 95.4 (Min: 93, Max: 99)
* **Rata-rata CV**: 0.236
* **Karakteristik**: Menggunakan sudut pandang orang pertama dengan kalimat yang mengalir santai. Hanya satu sampel (Catatan Perjalanan Kereta Api) yang memicu anomali runtutan kalimat panjang di zona 15 sampai 23 kata.

### C. Fiksi dan Sastra Klasik (5 Sampel)
* **Rata-rata Skor**: 94.6 (Min: 89, Max: 100)
* **Rata-rata CV**: 0.205
* **Karakteristik**: Karya klasik (Marah Rusli, Abdul Muis, Merari Siregar, Mochtar Lubis, Pramoedya) banyak menggunakan klausa terikat panjang bergaya Melayu tinggi, menghasilkan CV yang relatif rendah (0.10 sampai 0.24). Namun skor tetap berada di atas 89 berkat struktur leksikal yang kaya dan tanpa simetri kaku.

### D. Karya Tulis Ilmiah dan Teknis (5 Sampel)
* **Rata-rata Skor**: 95.2 (Min: 88, Max: 100)
* **Rata-rata CV**: 0.197
* **Karakteristik**: Teks ilmiah cenderung berkalimat padat informasi dan seragam panjangnya. Satu sampel (Jurnal Ekonomi Pertanian) terkena penalti ganda variasi rendah dan simetri ritme, menghasilkan skor terendah dalam uji ini (88), yang tetap jauh di atas batas bahaya.

---

## 4. Tabel Detail Evaluasi 20 Sampel

| ID Sampel | Genre | Sumber / Penulis | Kata | Kalimat | CV | Skor | Keyakinan | Anomali Terdeteksi |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `gen_news_01` | Berita | Investigasi Citarum | 165 | 7 | 0.229 | 96 | MEDIUM | Variasi rendah (penalti -4) |
| `gen_news_02` | Berita | Wayang Surakarta | 148 | 7 | 0.320 | 100 | LOW | Tidak ada |
| `gen_news_03` | Berita | Beras Cipinang | 143 | 6 | 0.212 | 95 | LOW | Variasi rendah (penalti -5) |
| `gen_news_04` | Berita | Bencana Cuaca BPBD | 141 | 6 | 0.197 | 94 | LOW | Variasi rendah (penalti -6) |
| `gen_news_05` | Berita | Sengketa Agraria Tirto | 142 | 6 | 0.226 | 96 | LOW | Variasi rendah (penalti -4) |
| `gen_blog_01` | Blog | Pagi di Braga | 149 | 6 | 0.223 | 96 | LOW | Variasi rendah (penalti -4) |
| `gen_blog_02` | Blog | Kos-kosan Sleman | 158 | 6 | 0.181 | 93 | MEDIUM | Variasi rendah (penalti -7) |
| `gen_blog_03` | Blog | Kereta Matarmaja | 152 | 6 | 0.265 | 93 | LOW | Variasi rendah (-2), Long run 1 (-5) |
| `gen_blog_04` | Blog | Kerja dari Kamar | 147 | 6 | 0.280 | 99 | LOW | Variasi rendah (penalti -1) |
| `gen_blog_05` | Blog | Tumpukan Buku Tsundoku | 157 | 6 | 0.233 | 96 | MEDIUM | Variasi rendah (penalti -4) |
| `gen_novel_01` | Fiksi | Sitti Nurbaya (1922) | 144 | 6 | 0.194 | 94 | LOW | Variasi rendah (penalti -6) |
| `gen_novel_02` | Fiksi | Salah Asuhan (1928) | 149 | 6 | 0.344 | 100 | LOW | Tidak ada |
| `gen_novel_03` | Fiksi | Azab dan Sengsara (1920) | 137 | 6 | 0.173 | 93 | LOW | Variasi rendah (penalti -7) |
| `gen_novel_04` | Fiksi | Senja di Jakarta (1970) | 139 | 6 | 0.100 | 89 | LOW | Variasi rendah (penalti -11) |
| `gen_novel_05` | Fiksi | Cerita dari Blora (1952) | 150 | 6 | 0.240 | 97 | LOW | Variasi rendah (penalti -3) |
| `gen_tech_01` | Ilmiah | Vegetasi Hutan LIPI | 141 | 6 | 0.120 | 90 | LOW | Variasi rendah (penalti -10) |
| `gen_tech_02` | Ilmiah | Morfosintaksis Melayu | 143 | 6 | 0.263 | 98 | LOW | Variasi rendah (penalti -2) |
| `gen_tech_03` | Ilmiah | Arsitektur TCP Reno/BBR | 136 | 6 | 0.320 | 100 | LOW | Tidak ada |
| `gen_tech_04` | Ilmiah | Rantai Pasok Kedelai | 141 | 6 | 0.264 | 88 | LOW | Variasi rendah (-2), Simetri ritme 1 (-10) |
| `gen_tech_05` | Ilmiah | Keramik Selat Malaka | 142 | 6 | 0.334 | 100 | LOW | Tidak ada |

---

## 5. Temuan Penting & Evaluasi Kritis

1. **Nol Kepositifan Palsu**: Tidak ada satupun teks manusia yang mendapatkan vonis anomali berat atau nilai di bawah ambang kelulusan 70.
2. **Karakteristik CV Alami Tulisan Indonesia**: Data empiris 20 sampel ini menunjukkan bahwa nilai rata-rata CV tulisan manusia teratur berkisar di angka 0.22 sampai 0.25, sedikit di bawah benchmark teoretis 0.30. Penalti gradien proporsional pada Fase 6 berhasil meredam dampak perbedaan ini sehingga tidak ada teks yang terhukum secara tidak proporsional.
3. **Absennya Leksikon Klise**: Nol kata dalam daftar leksikon terpicu pada 20 sampel tulisan manusia asli ini. Hal ini menegaskan bahwa leksikon yang ada tidak memicu alarm palsu pada teks biasa, meski efektivitasnya dalam menangkap teks AI tetap rendah.
