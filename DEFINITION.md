# Definisi, Ruang Lingkup, dan Batasan ProseSentinel

Dokumen ini menetapkan posisi teknis, tujuan resmi, dan batasan etis penggunaan ProseSentinel. Setiap pengembang, kontributor, dan pengguna wajib mematuhi panduan ini.

---

## 1. Tujuan Utama (Primary Purpose)

ProseSentinel adalah perkakas baris perintah (CLI) untuk **analisis dinamika ritme prosa dan deteksi anomali gaya tulisan (stylometric rhythm analysis)**.

Fungsi intinya meliputi:
1. **Pemeriksaan Dinamika Ritme Kalimat**: Mengukur koefisien variasi (burstiness CV) dan sebaran panjang kalimat untuk mencegah prosa yang monoton atau menjemukan pembaca.
2. **Pendeteksian Keseragaman Ritme (Cadence Symmetry & Uniform Runs)**: Menandai runtutan kalimat yang memiliki panjang seragam di zona tengah (14 sampai 24 kata), yang sering menimbulkan keletihan membaca.
3. **Pemeriksaan Kohesi Paragraf**: Menandai paragraf dengan pembuka kalimat yang berulang secara berlebihan.
4. **Pengukuran Kepadatan Kata Klise**: Menghitung frekuensi leksikon formulaik dan transisi klise sebagai bahan pertimbangan penyuntingan naskah.

---

## 2. Tujuan Sekunder (Secondary Purpose)

ProseSentinel berfungsi sebagai **linter konvensi editorial teks (editorial convention linter)**:
1. **Pemeriksaan Konvensi Tanda Pisah**: Memeriksa penggunaan tanda pisah (em dash, en dash, spaced double dash) bagi penerbit atau penulis yang mengadopsi standar penulisan tanpa tanda pisah.
2. **Pemeriksaan Kebersihan Tipografi**: Mendeteksi spasi ganda yang tidak disengaja.
3. **Pemeriksaan Tag Dialog**: Menghitung proporsi dan repetisi kata pengiring dialog pada naskah fiksi.

Pemeriksaan sekunder ini sepenuhnya terpisah dari penilaian gaya tulisan dan tidak mengurangi skor dinamika ritme.

---

## 3. Apa yang BUKAN Menjadi Fungsi ProseSentinel (What It Is NOT)

1. **BUKAN DETEKTOR KECERDASAN BUATAN (NOT AN AI DETECTOR)**:
   ProseSentinel tidak memiliki kemampuan untuk membedakan secara deterministik apakah suatu teks ditulis oleh manusia atau dibuat oleh model bahasa kecerdasan buatan.
2. **BUKAN PENENTU ASAL-USUL KEPENGARANGAN (NOT A PROVENANCE ENGINE)**:
   ProseSentinel tidak dapat melacak identitas, kepemilikan hak cipta, atau rekam jejak penyuntingan suatu naskah.
3. **BUKAN PEMERIKSA PLAGIARISME (NOT A PLAGIARISM CHECKER)**:
   ProseSentinel tidak membandingkan teks dengan pangkalan data publikasi web atau basis data akademis.

---

## 4. Klaim yang Dilarang Keras (Prohibited Claims)

Pengembang, distributor, dan pengguna dilarang keras membuat klaim berikut:
1. **Dilarang Mengklaim Persentase Akurasi Deteksi AI**:
   Pernyataan seperti "akurasi deteksi AI 95%" atau "mampu membedakan tulisan manusia dan AI" adalah klaim palsu dan menyesatkan secara ilmiah.
2. **Dilarang Memberi Vonis Biner Kepengarangan**:
   Sistem dilarang menampilkan label keputusan seperti "Human-Written", "AI-Generated", atau "Fake Text".
3. **Dilarang Menjadikan Sistem Alat Vonis Integritas Akademik**:
   Hasil analisis ProseSentinel tidak boleh dijadikan dasar tunggal untuk menuduh siswa, mahasiswa, peneliti, atau karyawan melakukan kecurangan atau pelanggaran etika kepengarangan.
4. **Dilarang Mengklaim Teks Skor Rendah Pasti Buatan Mesin**:
   Skor rendah pada ProseSentinel hanya menunjukkan bahwa teks tersebut memiliki ritme kalimat yang seragam atau repetitif, bukan membuktikan bahwa teks tersebut dibuat oleh mesin. Tulisan manusia bergenre hukum, teknis, dan birokratis dapat mencetak skor rendah secara alami.

---

## 5. Pengguna Sasaran (Target Audience)

ProseSentinel dirancang khusus untuk:
1. **Penulis dan Novelis**: Memeriksa apakah naskah cerita mengalir dinamis atau terjebak dalam ritme kalimat yang datar.
2. **Editor dan Penyunting Naskah**: Membantu memindai artikel panjang untuk menemukan bagian-bagian paragraf yang membutuhkan perbaikan variasi struktur kalimat.
3. **Jurnalis dan Penulis Esai**: Menjaga agar laporan dan esai opini tidak menjemukan pembaca dengan pola pembuka kalimat yang monoton.
4. **Pembuat Konten dan Komunikator Korporat**: Menghindari gaya bahasa klise dan kalimat yang terlalu kaku sebelum naskah dipublikasikan.
