# Laporan Riset Plugin Antigravity (Fase 9B)

Dokumen ini menyajikan hasil riset menyeluruh terhadap arsitektur kustomisasi dan sistem plugin pada Google Antigravity (AGY), berdasarkan dokumentasi internal resmi dan instalasi konfigurasi nyata pada sistem.

---

## 1. Apa Itu Plugin Antigravity

Plugin Antigravity adalah **paket bundel deklaratif terstruktur (namespaced bundle)** yang mengemas aturan (Rules), keahlian alur kerja (Skills), pemicu siklus hidup (Lifecycle Hooks), dan konfigurasi protokol konteks model (MCP Server Configurations) ke dalam satu unit yang dapat didistribusikan.

Plugin bukan merupakan ekstensi biner atau modul runtime internal yang di-load langsung ke memori proses inti Antigravity. Sebaliknya, plugin berfungsi sebagai wadah agregator yang mengintegrasikan kemampuan eksternal ke dalam sistem prompt, toolset, dan alur kerja agen secara native.

---

## 2. Format dan Struktur Direktori Plugin

Setiap plugin Antigravity wajib berada di dalam subdirektori dengan nama plugin tersebut di bawah folder `plugins/`:

```text
plugins/<nama_plugin>/
├── plugin.json       # Wajib: Berkas manifes deklarasi plugin
├── mcp_config.json   # Opsional: Definisi server MCP (stdio / SSE)
├── hooks.json        # Opsional: Skrip pemicu siklus hidup agen
├── rules/            # Opsional: Aturan kontekstual agen (AGENTS.md)
│   └── AGENTS.md
└── skills/           # Opsional: Panduan instruksi alur kerja (on-demand)
    └── <nama_skill>/
        └── SKILL.md
```

### Manifes `plugin.json`
Berkas penanda utama keberadaan plugin:
```json
{
  "name": "prose-sentinel",
  "version": "1.0.0",
  "description": "Perkakas analisis ritme prosa dan editorial linter untuk penulisan bebas gaya klise dan kalimat monoton."
}
```

---

## 3. Antarmuka dan Mekanisme API Plugin

Antigravity tidak menyediakan library/SDK pemrograman khusus (seperti Python SDK atau Node.js library) yang di-import ke kode aplikasi untuk menjadi "plugin". Integrasi fungsionalitas tool dilakukan melalui empat komponen standar:

1. **Model Context Protocol (MCP)** via `mcp_config.json`:
   * Menggunakan transport `stdio` (untuk file executable lokal / CLI) atau `SSE` (untuk layanan remote).
   * Format:
     ```json
     {
       "mcpServers": {
         "prose-sentinel": {
           "command": "sentinel",
           "args": ["--json"]
         }
       }
     }
     ```
   * Ketika Antigravity mendeteksi MCP server, alat-alat (tools) yang disediakan otomatis diinjeksi ke dalam daftar alat native agen.
2. **Keahlian Alur Kerja (Skills)** via `skills/<nama>/SKILL.md`:
   * Menggunakan mekanisme progressive disclosure. Agen membaca deskripsi skill saat dibutuhkan dan mengeksekusi CLI atau fungsi terkait menggunakan tool yang tersedia.
3. **Aturan Perilaku (Rules)** via `rules/AGENTS.md`:
   * Diinjeksi ke dalam prompt agen saat kondisi tertentu terpenuhi (misalnya saat memproses file teks naskah atau saat slash command tertentu dipanggil).
4. **Kait Siklus Hidup (Hooks)** via `hooks.json`:
   * Mengeksekusi perintah shell pada event `PreToolUse`, `PostToolUse`, `PreInvocation`, `PostInvocation`, atau `Stop`.

---

## 4. Cara Registrasi Plugin

Antigravity menyediakan dua mekanisme penemuan (discovery):

### A. Penemuan Otomatis (Automatic Discovery)
* **Tingkat Global (Machine-Local)**: Tempatkan folder plugin di:
  `~/.gemini/config/plugins/<nama_plugin>/`
  (Pada Windows: `C:\Users\<User>\.gemini\config\plugins\<nama_plugin>\`)
  Plugin yang diletakkan di lokasi ini otomatis aktif untuk semua proyek dan sesi percakapan.
* **Tingkat Workspace (Project-Specific)**: Tempatkan folder plugin di:
  `.agents/plugins/<nama_plugin>/` pada root direktori repositori.

### B. Registrasi Eksplisit via `plugins.json`
Jika plugin disimpan di luar lokasi standar, daftarkan jalurnya di `plugins.json`:
```json
{
  "entries": [
    {
      "path": "C:/Users/ACER NITRO/.gemini/antigravity/scratch/prose-sentinel/antigravity-plugin"
    }
  ]
}
```

### C. Pengaturan Status Aktif/Nonaktif
Secara bawaan plugin yang ditemukan berstatus aktif. Status dapat diatur melalui `config.json` di bawah objek `plugins`:
```json
{
  "plugins": {
    "prose-sentinel": { "enabled": true }
  }
}
```

---

## 5. Cara Menguji (Testing) Plugin

1. **Verifikasi Pemuatan Sistem**:
   Mulai sesi percakapan baru di Antigravity. Periksa apakah nama plugin dan aturannya muncul pada blok `<user_rules>` atau daftar `<skills>`.
2. **Uji Eksekusi Alur Kerja**:
   Minta agen memeriksa sebuah file teks menggunakan aturan plugin atau panggil slash command yang didaftarkan.
3. **Uji Alat MCP (jika menyertakan MCP Server)**:
   Periksa menu **Additional Options (...) > MCP Servers** di antarmuka Antigravity untuk memastikan server terhubung dan daftar tools terdaftar dengan benar.

---

## 6. Contoh Plugin Riil di Sistem Pengguna

Pada mesin pengguna saat ini, terdapat empat plugin nyata yang terpasang di `C:\Users\ACER NITRO\.gemini\config\plugins\`:
1. **`anti-slop-code`**:
   * Memuat `plugin.json`, `rules/AGENTS.md`, dan skill `skills/anti-slop-code/SKILL.md`.
2. **`pro-architect`**:
   * Memuat `plugin.json`, `rules/AGENTS.md`, dan skill yang dipicu oleh slash command `/architect` atau `/blueprint`.
3. **`pro-ui`**:
   * Memuat `plugin.json`, `rules/AGENTS.md`, dan skill yang dipicu oleh slash command `/ui` atau `/design`.
4. **`anti-slop-writing`**:
   * Memuat `plugin.json` dan panduan penulisan teks manusiawi.

---

## 7. Batasan (Limitations)

1. **Bukan Shared Library (.dll / .so)**: Plugin tidak bisa menginjeksi kode C/C++ atau pustaka internal secara langsung ke mesin eksekusi agen.
2. **Komunikasi Lewat Standar Antarmuka**: Seluruh interaksi CLI harus dilakukan via `run_command` (shell) atau protokol JSON-RPC standar via MCP (Model Context Protocol).
3. **Kepatuhan Privasi**: Naskah yang diproses oleh plugin lokal tetap berada di lingkungan pengguna dan tidak dikirim ke server luar kecuali dideklarasikan secara eksplisit.

---

## 8. Sumber Dokumentasi dan Rujukan

Riset ini bersumber langsung dari dokumentasi resmi Antigravity yang tersimpan secara lokal pada sistem:
* Panduan Kustomisasi Umum: `C:\Users\ACER NITRO\.gemini\antigravity\builtin\skills\agy-customizations\SKILL.md`
* Spesifikasi Plugin: `C:\Users\ACER NITRO\.gemini\antigravity\builtin\skills\agy-customizations\docs\plugins.md`
* Spesifikasi MCP Server: `C:\Users\ACER NITRO\.gemini\antigravity\builtin\skills\agy-customizations\docs\mcp_servers.md`
* Spesifikasi Lifecycle Hooks: `C:\Users\ACER NITRO\.gemini\antigravity\builtin\skills\agy-customizations\docs\hooks.md`
* Spesifikasi Konfigurasi JSON: `C:\Users\ACER NITRO\.gemini\antigravity\builtin\skills\agy-customizations\docs\json_configs.md`
* Contoh Nyata Terpasang: `C:\Users\ACER NITRO\.gemini\config\plugins\`
