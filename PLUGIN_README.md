# Sentinel Plugin for Antigravity

Plugin integrasi resmi untuk menggunakan ProseSentinel langsung di dalam Google Antigravity.

---

## 1. Pemasangan (Installation)

1. Pastikan CLI `sentinel` sudah terpasang di lingkungan Python lokal:
   ```bash
   pip install -e .
   ```
2. Salin folder plugin ke direktori konfigurasi global Antigravity:
   ```bash
   # Jalur global:
   ~/.gemini/config/plugins/sentinel/
   # Pada Windows:
   C:\Users\<User>\.gemini\config\plugins\sentinel\
   ```
3. Mulai ulang sesi Antigravity atau buka percakapan baru.

---

## 2. Penggunaan (Usage)

Panggil langsung melalui slash command di obrolan Antigravity:
```text
/sentinel bab1.md
```

Atau minta agen secara natural:
```text
"Periksa ritme dan variasi kalimat pada naskah artikel.md"
```

Agen akan menjalankan `sentinel <file> --json`, membedah anomali ritme kalimat, dan menyajikan ringkasan editorial tanpa membebani jendela konteks.

---

## 3. Pencopotan (Uninstallation)

Cukup hapus folder plugin dari direktori konfigurasi:
```bash
Remove-Item -Recurse "C:\Users\<User>\.gemini\config\plugins\sentinel"
```

---

## 4. Pemecahan Masalah (Troubleshooting)

* **Plugin tidak terdeteksi**: Pastikan berkas `plugin.json` berada tepat di bawah folder `plugins/sentinel/`, valid secara sintaksis, lalu mulai ulang percakapan.
* **Perintah tidak berjalan**: Pastikan perintah `sentinel` dapat dipanggil dari terminal PowerShell (cek dengan `sentinel -V`).
* **Galat saat analisis**: Jalankan `sentinel <file> --debug` untuk melihat rincian penelusuran galat teknis di terminal.
