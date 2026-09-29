# Panduan Antarmuka Baris Perintah ProseSentinel (CLI)

Dokumen ini menjelaskan seluruh opsi perintah, kode keluar (exit codes), dan pola integrasi pipeline untuk perkakas baris perintah `sentinel`.

---

## 1. Sintaks Dasar

```bash
sentinel [OPSI] [PATH ...]
```

Argumen `PATH` dapat berupa:
* Jalur file tunggal: `sentinel naskah.txt`
* Pola glob wildcard: `sentinel "bab/*.md"`
* Direktori: `sentinel src/content/` (akan memindai seluruh file `.md` dan `.txt` secara rekursif)
* Simbol minus `-` untuk membaca aliran input standar (STDIN): `cat naskah.txt | sentinel -`

---

## 2. Daftar Opsi dan Flag

| Flag | Deskripsi | Contoh |
| :--- | :--- | :--- |
| `-h`, `--help` | Menampilkan pesan panduan bantuan dan opsi yang tersedia | `sentinel --help` |
| `-V`, `--version` | Menampilkan versi aplikasi | `sentinel -V` |
| `--stdin` | Membaca naskah langsung dari STDIN | `echo "Teks..." \| sentinel --stdin` |
| `--json` | Menghasilkan keluaran murni JSON ke STDOUT | `sentinel naskah.txt --json` |
| `-q`, `--quiet` | Mode ringkas: hanya mencetak baris metrik dan tingkat keyakinan | `sentinel naskah.txt -q` |
| `--fix` | Memperbaiki tanda pisah dan spasi ganda secara otomatis | `sentinel naskah.txt --fix` |
| `-o`, `--output` | Menentukan lokasi file keluaran baru saat memakai `--fix` | `sentinel naskah.txt --fix -o hasil.txt` |
| `--stdout` | Menampilkan naskah hasil perbaikan ke STDOUT tanpa menulis ke file | `sentinel naskah.txt --fix --stdout` |
| `--no-color` | Menonaktifkan kode warna ANSI pada laporan terminal | `sentinel naskah.txt --no-color` |
| `-v`, `--verbose` | Mengaktifkan pencatatan informasi operasional ke STDERR | `sentinel naskah.txt -v` |
| `--debug` | Mengaktifkan log diagnostik mendalam dan menampilkan stack trace jika galat | `sentinel naskah.txt --debug` |

---

## 3. Standar Kode Keluar (Exit Codes)

ProseSentinel menggunakan kode keluar konsisten untuk integrasi skrip shell dan CI/CD:

* **`0` (Sukses)**: Analisis berhasil dijalankan tanpa galat sistem.
* **`1` (Galat Operasional)**: File gagal dibaca (misalnya melebihi batas ukuran file, izin akses ditolak, atau file biner).
* **`2` (Argumen Tidak Valid)**:
  * Argumen perintah tidak dikenali.
  * File yang diminta secara spesifik tidak ditemukan di disk.
  * Perintah dipanggil tanpa argumen file dan tanpa input STDIN.

---

## 4. Contoh Pola Penggunaan Konkret

### A. Analisis Sederhana Naskah
```bash
sentinel bab1.md
```

### B. Memperbaiki Tanda Pisah Tipografi Secara Langsung di Tempat (In-Place)
```bash
sentinel bab1.md --fix
```

### C. Mengalirkan Teks Lewat Pipeline dan Memproses JSON dengan `jq`
```bash
cat draft.txt | sentinel --stdin --json | jq .metrics.burstiness_cv
```

### D. Mode Debugging Mendalam untuk Menelusuri Jalannya Analisis
```bash
sentinel bab1.md --debug
```
Pencatatan diagnostik akan dicetak ke `stderr`, sementara laporan naskah tetap dicetak bersih ke `stdout`.
