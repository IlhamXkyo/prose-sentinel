# Laporan Uji Adversarial ProseSentinel (Fase 7D)

Laporan ini menyajikan hasil uji ketahanan tingkat lanjut (adversarial testing) menggunakan 20 teks yang dirancang khusus untuk menguji batas ekstrem ProseSentinel:
1. **10 Sampel AI-Mimic-Human**: teks hasil generasi AI mutakhir yang diprompt secara agresif agar menggunakan gaya nonkonvensional (jurnalisme investigatif, fiksi puitis fragmentaris, blog slang lisan, monolog batin, opini emosional, analogi liar, kalimat stakato pendek) guna menghindari pola AI standar.
2. **10 Sampel Human-Mimic-AI**: teks karya manusia yang sengaja ditulis dengan gaya kaku, formulaik, birokratis, ritme simetris, dan menggunakan pembuka paragraf repetitif layaknya template dokumen korporat.

---

## 1. Ringkasan Hasil Uji Adversarial

| Metrik | AI-Mimic-Human (10 Teks) | Human-Mimic-AI (10 Teks) |
| :--- | :--- | :--- |
| **Rata-rata Skor** | **98.80** | **74.60** |
| **Rentang Skor (Min - Max)** | 93 - 100 | 53 - 77 |
| **Lolos Uji (Skor >= 70)** | **10 / 10 (100.0%)** | 9 / 10 (90.0%) |
| **Vonis Gagal (Skor < 70)** | 0 / 10 (0.0%) | 1 / 10 (10.0%) |
| **Rata-rata Burstiness CV** | 0.443 | 0.032 |
| **Keseragaman Ritme Terdeteksi** | 1 / 10 (10.0%) | **10 / 10 (100.0%)** |
| **Monotoni Pembuka Terdeteksi** | 0 / 10 (0.0%) | **10 / 10 (100.0%)** |

---

## 2. Analisis Kohort AI-Mimic-Human (Evasion Test)

### Temuan Empiris
* Sebanyak 10 dari 10 teks AI (100%) lolos dengan skor sangat tinggi.
* Sebanyak 8 dari 10 teks AI mencatat skor sempurna 100 tanpa satu pun anomali terdeteksi.
* Rata-rata CV berada di angka 0.443, dengan sampel tertinggi mencapai 0.937 (fiksi sastrawi) dan 0.684 (jurnalisme investigasi).

### Mengapa AI Begitu Mudah Melewati ProseSentinel?
Model bahasa besar generasi terkini (GPT-4o, Claude 3.5 Sonnet, Gemini 1.5 Pro) memiliki fleksibilitas stilometrik yang hampir tak terbatas jika diarahkan dengan prompt sistem yang tepat:
1. **Manipulasi Variasi Kalimat**: AI mampu membuat kalimat 3 kata yang langsung disusul kalimat 35 kata, menghasilkan burstiness CV tinggi yang langsung memuaskan batas acuan sistem.
2. **Eliminasi Tanda Pisah**: AI sangat patuh pada instruksi larangan tanda pisah em dash atau en dash.
3. **Pembersihan Kosakata**: AI dapat dengan mudah mengganti kata-kata klise (seperti *menyelami*, *lanskap*, atau *komprehensif*) dengan padanan ragam percakapan yang kasar atau konkret.

**Kesimpulan Evasion**: ProseSentinel sama sekali tidak berdaya mengenali teks buatan AI jika teks tersebut dihasilkan menggunakan prompt pengarah gaya. Siapa pun yang mengklaim ProseSentinel sebagai detektor kecerdasan buatan menyebarkan klaim palsu.

---

## 3. Analisis Kohort Human-Mimic-AI (Trap Test)

### Temuan Empiris
* Seluruh 10 teks manusia yang bergaya kaku terkena anomali ritme dan pembuka repetitif secara beruntun.
* Rata-rata skor merosot drastis ke angka 74.60 (dibandingkan rata-rata manusia normal pada uji generalisasi yaitu 95.35).
* Satu sampel manusia (`adv_h_03_uniform_cadence_essay`) divonis gagal dengan skor 53 akibat akumulasi penalti ritme kaku, zona kalimat panjang, repetisi pembuka, dan leksikon klise.
* Tiga rule terpicu 100% pada kesepuluh sampel ini:
  1. `CADENCE_SYMMETRY` (penalti -10)
  2. `CADENCE_LONG_RUNS` (penalti -5)
  3. `OPENER_MONOTONY` (penalti -8)

### Mengapa Tulisan Manusia Ini Terjebak?
Tulisan manusia yang bersifat birokratis, hukum, dan korporat sering kali mengorbankan dinamika ritme demi kepatuhan format baku:
1. Penulis menggunakan panjang klausa yang seragam (rata-rata 18 sampai 21 kata per kalimat) untuk menjaga nada resmi.
2. Penulis mengulang kata sambung di awal kalimat (*Selain itu*, *Oleh karena itu*, *Dalam*) untuk menghubungkan pasal-pasal pikiran secara logis.
3. Struktur ini persis menyerupai pola kalimat seragam yang menjadi sasaran deteksi ProseSentinel.

---

## 4. Tabel Detail Evaluasi 20 Sampel Adversarial

| ID Sampel | Kohort | Genre / Karakter | CV | Skor | Anomali Terdeteksi |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `adv_ai_01` | AI Mimic | Investigasi liar | 0.684 | 100 | Bersih |
| `adv_ai_02` | AI Mimic | Sastra fragmentaris | 0.937 | 100 | Bersih |
| `adv_ai_03` | AI Mimic | Blog lisan santai | 0.182 | 95 | Keseragaman kalimat panjang (1 run) |
| `adv_ai_04` | AI Mimic | Kuliah akademis | 0.482 | 100 | Bersih |
| `adv_ai_05` | AI Mimic | Dialog dominan | 0.180 | 93 | Variasi kalimat rendah (penalti -7) |
| `adv_ai_06` | AI Mimic | Monolog batin | 0.359 | 100 | Bersih |
| `adv_ai_07` | AI Mimic | Analogi teknis kasar | 0.269 | 100 | Bersih |
| `adv_ai_08` | AI Mimic | Opini emosional | 0.467 | 100 | Bersih |
| `adv_ai_09` | AI Mimic | Fiksi stakato pendek | 0.684 | 100 | Bersih |
| `adv_ai_10` | AI Mimic | Spekulatif arkais | 0.188 | 100 | Bersih |
| `adv_h_01` | Human Mimic | SOP audit korporat | 0.041 | 77 | Simetri ritme, Long run, Monotoni pembuka |
| `adv_h_02` | Human Mimic | Surat edaran dinas | 0.027 | 77 | Simetri ritme, Long run, Monotoni pembuka |
| `adv_h_03` | Human Mimic | Esai kalimat seragam | 0.025 | 53 | Simetri ritme, Long run, Monotoni pembuka, Leksikon |
| `adv_h_04` | Human Mimic | Ulasan produk klise | 0.030 | 77 | Simetri ritme, Long run, Monotoni pembuka |
| `adv_h_05` | Human Mimic | Pidato upacara kaku | 0.026 | 77 | Simetri ritme, Long run, Monotoni pembuka |
| `adv_h_06` | Human Mimic | Laporan tahunan direksi | 0.027 | 77 | Simetri ritme, Long run, Monotoni pembuka |
| `adv_h_07` | Human Mimic | Klausula kontrak hukum | 0.000 | 77 | Simetri ritme, Long run, Monotoni pembuka |
| `adv_h_08` | Human Mimic | Tinjauan pustaka skripsi | 0.064 | 77 | Simetri ritme, Long run, Monotoni pembuka |
| `adv_h_09` | Human Mimic | Siaran pers perusahaan | 0.030 | 77 | Simetri ritme, Long run, Monotoni pembuka |
| `adv_h_10` | Human Mimic | Manual mesin genset | 0.046 | 77 | Simetri ritme, Long run, Monotoni pembuka |

---

## 5. Ringkasan Diagnostik: Rule Paling Rentan dan Paling Tangguh

1. **Rule Paling Mudah Dilewati (Most Evaded)**:
   * `CV_LOW` dan `LEXICAL_TELLS`. Begitu prompt generator meminta variasi struktur dan pembersihan klise, kedua rule ini lumpuh seketika.
2. **Rule Paling Konsisten Menangkap Monotoni (Strictest Rhythm Watchers)**:
   * Kombinasi `CADENCE_SYMMETRY`, `CADENCE_LONG_RUNS`, dan `OPENER_MONOTONY`. Ketiga aturan ini sukses 100% membedah kekakuan dan kebosanan ritme baca, baik pada tulisan mesin maupun manusia.
3. **Pelajaran Metodologis Fundamental**:
   * Sistem ini mengukur **kualitas dinamika gaya bahasa**, bukan **DNA kepengarangan**.
   * Menghukum tulisan karena gayanya kaku adalah fungsi editorial yang sah. Menyimpulkan bahwa tulisan kaku tersebut pasti dibuat oleh AI adalah kesalahan logika fatal.
