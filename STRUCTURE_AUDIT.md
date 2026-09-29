# Audit Struktur Repositori ProseSentinel (Fase 8A)

Dokumen ini memetakan kondisi aktual repositori ProseSentinel, mengidentifikasi ketidakkonsistenan tata letak, dan mengusulkan struktur produksi yang bersih tanpa menghilangkan data empiris dari fase evaluasi sebelumnya.

---

## 1. Analisis Struktur Aktual

### A. Kondisi Direktori Saat Ini
```text
prose-sentinel/
├── adversarial/            # Dataset & evaluasi adversarial 20 sampel (Fase 7D)
├── benchmark/              # Dataset & hasil 40 sampel benchmark (Fase 6 & 7A)
├── examples/               # Contoh teks input awal
├── generalization/         # Dataset & hasil 20 sampel eksternal (Fase 7B)
├── redteam/                # Uji red-team awal 30 kasus & 4 versi
├── sentinel/               # Kode sumber modul utama
│   ├── __init__.py
│   ├── __main__.py
│   ├── analyzer.py
│   ├── cli.py
│   ├── fixer.py
│   ├── reporter.py
│   └── rules.py
├── tests/                  # 19 unit test eksisting
├── ADVERSARIAL_REPORT.md   # Laporan hasil Fase 7D
├── AUDIT_REPORT.md         # Laporan audit metodologi Fase 6
├── DEFINITION.md           # Definisi resmi batasan tool (Fase 7C)
├── GENERALIZATION_REPORT.md # Laporan hasil Fase 7B
├── PHASE6_REPORT.md        # Laporan komparasi Fase 6
├── PHASE7_REPORT.md        # Laporan sintesis Fase 7
├── README.md               # Dokumentasi umum awal
├── RULE_AUDIT.md           # Laporan hit rate rule Fase 7A
└── sentinel.bat            # Skrip batch peluncur CLI lokal
```

### B. Temuan & Masalah
1. **Penyebaran Dokumentasi di Root**:
   Terdapat 7 file laporan markdown hasil riset di direktori root (`*_REPORT.md`, `DEFINITION.md`, `RULE_AUDIT.md`). Hal ini membuat root repositori terasa padat dan membingungkan pengguna baru yang hanya mencari cara instalasi dan penggunaan.
2. **Belum Ada Standar Packaging**:
   Belum ada `pyproject.toml`. Pengguna harus menjalankan perintah lewat Python manual atau `sentinel.bat`, bukan sebagai paket CLI standar yang dapat diinstal via pip (`pip install -e .`).
3. **Pemisahan Konfigurasi Belum Terjadi**:
   Seluruh konstanta dan threshold stilometri masih berada di `sentinel/rules.py` bercampur dengan daftar regex leksikon, tanpa mekanisme konfigurasi terpusat atau dukungan environment variable.
4. **Folder Dokumentasi Khusus Belum Ada**:
   Belum ada folder `docs/` yang memuat referensi API (`docs/API.md`) dan panduan baris perintah (`docs/CLI.md`).
5. **CI/CD Belum Dikonfigurasi**:
   Belum ada folder `.github/workflows/` untuk pengujian otomatis lintas versi Python.

---

## 2. Usulan Struktur Direktori Produksi

```text
prose-sentinel/
├── .github/
│   └── workflows/
│       └── test.yml        # CI otomatis untuk Python 3.10, 3.11, 3.12
├── docs/
│   ├── API.md              # Spesifikasi dan contoh pemanggilan API Python
│   ├── CLI.md              # Panduan lengkap opsi baris perintah
│   └── reports/            # Arsip laporan teknis dan riset empiris
│       ├── AUDIT_REPORT.md
│       ├── PHASE6_REPORT.md
│       ├── PHASE7_REPORT.md
│       ├── RULE_AUDIT.md
│       ├── GENERALIZATION_REPORT.md
│       └── ADVERSARIAL_REPORT.md
├── sentinel/
│   ├── __init__.py         # Ekspor fungsi publik: analyze, fix, format_report
│   ├── __main__.py         # Entry point python -m sentinel
│   ├── analyzer.py         # Logika segmentasi dan perhitungan stilometri
│   ├── cli.py              # Antarmuka CLI, parsing argumen, error handling
│   ├── config.py           # Sentralisasi konfigurasi, threshold, & env vars
│   ├── fixer.py            # Pembersihan tanda pisah editorial
│   ├── reporter.py         # Format keluaran teks dan JSON
│   └── rules.py            # Pola regex dan daftar leksikon
├── tests/
│   ├── test_analyzer.py    # Uji unit stilometri
│   ├── test_cli.py         # Uji unit antarmuka baris perintah
│   ├── test_config.py      # Uji unit konfigurasi dan env vars
│   ├── test_errors.py      # Uji unit penanganan galat dan batas ekstrem
│   └── test_fixer.py       # Uji unit pembersih editorial
├── benchmark/              # Dataset benchmark 40 sampel (dipertahankan)
├── generalization/         # Dataset generalisasi 20 sampel (dipertahankan)
├── adversarial/            # Dataset adversarial 20 sampel (dipertahankan)
├── DEFINITION.md           # Definisi etika dan batasan resmi (di root)
├── README.md               # Dokumentasi produksi ringkas, lugas, jujur
└── pyproject.toml          # Konfigurasi packaging standar (PEP 517/621)
```

---

## 3. Rencana Migrasi Bertahap

1. **Tahap 1 (Packaging)**: Tambahkan `pyproject.toml` dengan metadata paket, dependensi standar nol, dan entry point `sentinel = sentinel.cli:main`.
2. **Tahap 2 (Konfigurasi Terpusat)**: Ekstrak parameter dari `sentinel/rules.py` ke `sentinel/config.py` dengan dukungan env var override dan file `sentinel.toml`.
3. **Tahap 3 (Error Handling & Logging)**: Tambahkan penanganan pengecualian terperinci dan integrasi logging stdlib ke `stderr`.
4. **Tahap 4 (Dokumentasi API & CLI)**: Buat folder `docs/` dengan `docs/API.md` dan `docs/CLI.md`.
5. **Tahap 5 (Ekspansi Test)**: Tambahkan unit test untuk error handling, config override, exit codes, hingga mencapai minimal 30 test.
6. **Tahap 6 (CI & README)**: Siapkan `.github/workflows/test.yml` dan perbarui `README.md`.
