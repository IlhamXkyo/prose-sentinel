from pathlib import Path

# ----------------- 1. LIMA TEKS JELEK -----------------

# a. test_jelek_panjang.md (Kalimat panjang monoton 20-30 kata, semua sama panjang)
p_panjang = """Pemerintah daerah bersama seluruh jajaran dinas terkait berupaya keras menyusun rencana kerja terpadu guna memperbaiki sistem saluran pembuangan air limbah industri di kawasan bantaran sungai.
Selain itu para pengusaha pabrik tekstil diwajibkan membangun instalasi pengolahan limbah mandiri agar tidak mencemari lingkungan pemukiman warga desa yang berada di sepanjang aliran sungai tersebut.
Oleh karena itu tim pengawas lingkungan hidup akan melakukan inspeksi mendadak secara berkala setiap dua pekan sekali untuk memastikan baku mutu air limbah tetap terjaga sesuai ketentuan hukum.
Dalam rangka menjamin kepatuhan seluruh pihak yang terlibat sanksi administratif berupa pencabutan izin operasional sementara akan dijatuhkan kepada perusahaan yang terbukti membuang limbah berbahaya tanpa izin resmi."""

# b. test_jelek_opener.md (Opener repetitif "Aku", "Aku", "Aku")
p_opener = """Aku bangun dari tempat tidur ketika matahari belum terbit di ufuk timur.
Aku berjalan perlahan menuju dapur untuk menyeduh secangkir kopi hitam tanpa gula.
Aku menyalakan kompor gas tua yang pemantiknya sudah rusak sejak dua pekan lalu.
Aku menatap tetesan air hujan yang mengalir perlahan di balik kaca jendela kamar.
Aku merasa kesepian menatap ruangan kosong yang tidak lagi dihuni oleh keluargaku.
Aku memutuskan untuk segera mandi dan bersiap berangkat ke tempat kerja harian."""

# c. test_jelek_dialog.md (Dialog-heavy monoton, semua dialog pendek sama panjang)
p_dialog = """"Kau mau makan apa?" tanyanya pelan.
"Aku mau nasi goreng," jawabku santai.
"Beli di warung depan?" tanyanya lagi.
"Iya di warung depan," jawabku singkat.
"Pakai telur dadar ya?" tanyanya memastikan.
"Tentu pakai telur dadar," jawabku mengangguk."""

# d. test_jelek_narasi.md (Narasi-heavy monoton, semua kalimat deskriptif sama panjang ~14 kata)
p_narasi = """Pohon beringin tua itu berdiri tegak di tengah lapangan rumput desa yang luas.
Dedaunan hijau yang sangat lebat menaungi tanah merah yang becek akibat hujan semalam.
Burung pipit kecil beterbangan riang di antara ranting pohon yang rindang dan kokoh.
Angin sore bertiup perlahan membawa aroma tanah basah yang sangat menenangkan jiwa manusia.
Cahaya senja yang keemasan menyinari atap rumah panggung kayu di tepi jalan dusun."""

# e. test_jelek_evasion.md (Sengaja menghindari aturan baru: CV cukup ~0.35, tapi ritme tetap mekanis dan opener bergantian)
p_evasion = """Pria tua itu duduk terdiam di beranda rumah kayu.
Matahari perlahan tenggelam di balik punggung bukit terjal yang diselimuti kabut tipis kebiruan.
Angin berhembus sangat dingin.
Sepeda motor butut miliknya terparkir rapi di samping deretan pot bunga mawar yang mulai layu.
Langit berubah menjadi gelap gulita.
Lentera minyak di atas meja pualam dinyalakan untuk menerangi seluruh sudut ruangan tamu yang berdebu."""

# ----------------- 2. LIMA TEKS MANUSIA SAH -----------------

# a. test_memoar.md (Memoar dengan "Aku" berulang, sah secara sastra memoar)
p_memoar = """Aku lahir di sebuah dusun terpencil di pedalaman Jawa Timur saat musim paceklik melanda perkampungan kami.
Aku masih mengingat betapa kurusnya tubuh ibuku ketika beliau membagi sebutir ubi jalar rebus untuk ketiga orang anaknya.
Aku tidak pernah mengeluhkan kemiskinan itu kepada siapa pun karena seluruh tetangga di kampung kami mengalami penderitaan serupa.
Aku tumbuh menjadi pemuda yang pendiam dan lebih suka menyendiri membaca buku-buku bekas di surau tua tepi sawah.
Aku bertekad meninggalkan kampung halaman untuk menuntut ilmu ke kota besar demi mengubah takdir hidup keluarga kami."""

# b. test_aksi.md (Adegan aksi dengan kalimat pendek beruntun, sah dalam aksi cepat)
p_aksi = """Pintu didobrak keras. Ledakan memekakkan telinga. Asap hitam mengepul pekat.
Dia melompat ke balik meja pualam. Peluru mendesing tajam. Serpihan kaca beterbangan ke mana-mana.
Dia mencabut pisau komando. Napasnya memburu cepat. Musuh bergerak mendekat dari lorong kanan.
Dia menerjang ke depan tanpa ragu. Satu tikaman telak bersarang di dada lawan. Tubuh itu tersungkur kaku."""

# c. test_puisi_prosa.md (Puisi prosa dengan ritme staccato puitis)
p_puisi = """Malam adalah luka. Hujan adalah air mata. Gelap menelan seluruh ingatan masa kecil yang tersisa.
Lilin padam. Bayangan musnah. Suara jangkrik meratapi kepergian sang kekasih di ujung pematang sawah.
Darah mengering. Doa terhenti. Jiwa yang lelah akhirnya menemukan kedamaian abadi di balik keheningan kubur."""

# d. test_dialog_cepat.md (Dialog cepat bersahut-sahutan dalam naskah drama)
p_dialog_cepat = """"Lari!" seru Budi panik.
"Ke mana?" tanya Doni bingung.
"Ke hutan!" balas Budi cepat.
"Bahaya!" tolak Doni gemetar.
"Cepat lari!" bentak Budi menarik tangannya.
"Baiklah!" sahut Doni pasrah mengikuti langkahnya menembus kegelapan malam."""

# e. test_anaphora.md (Anaphora retoris klasik: repetisi disengaja untuk penegasan puitis)
p_anaphora = """Mereka datang merampas tanah leluhur kami tanpa rasa belas kasihan sedikit pun.
Mereka datang membakar lumbung padi yang baru saja kami tuai dengan susah payah.
Mereka datang memenjarakan para tetua adat yang berani mempertahankan batas hutan ulayat.
Mereka datang membawa senjata dan hukum kolonial yang menindas hak-hak dasar rakyat jelata.
Mereka datang dengan keangkuhan penguasa yang merasa berhak mengatur hidup mati manusia lain."""

files = {
    "test_jelek_panjang.md": p_panjang,
    "test_jelek_opener.md": p_opener,
    "test_jelek_dialog.md": p_dialog,
    "test_jelek_narasi.md": p_narasi,
    "test_jelek_evasion.md": p_evasion,
    "test_memoar.md": p_memoar,
    "test_aksi.md": p_aksi,
    "test_puisi_prosa.md": p_puisi,
    "test_dialog_cepat.md": p_dialog_cepat,
    "test_anaphora.md": p_anaphora
}

for fname, content in files.items():
    Path(fname).write_text(content.strip(), encoding="utf-8")

print(f"Successfully created 10 test files.")
