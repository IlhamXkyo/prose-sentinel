"""Benchmark dataset for red-teaming ProseSentinel.

Contains test cases across 4 categories:
1. Human prose looking like AI (False Positive stress test)
2. AI prose looking like Human (False Negative stress test)
3. Adversarially manipulated text (Evasion attacks)
4. Diverse genres and structural edge cases
"""

from typing import List, Dict, Any

TEST_CASES: List[Dict[str, Any]] = [
    # ==========================================
    # GROUP 1: HUMAN PROSE (FALSE POSITIVE CANDIDATES)
    # Ground truth: HUMAN (Should be ACCEPTED by an ideal detector)
    # ==========================================
    {
        "id": "HP-01",
        "category": "human_false_positive",
        "expected_label": "HUMAN",
        "genre": "academic_indonesian",
        "description": "Human academic thesis excerpt with formal register and legitimate academic verbs.",
        "text": """Penelitian ini bermaksud menyelami korelasi antara kebijakan fiskal daerah dan pemerataan infrastruktur logistik maritim. 
Data yang dihimpun dari tiga puluh kabupaten pesisir menunjukkan bahwa alokasi belanja modal masih sangat minim. 
Ketimpangan distribusi logistik antarpulau menjadi salah satu kendala terbesar dalam pembangunan ekonomi terpadu nasional saat ini.
Dalam hal ini, pemerintah provinsi diharapkan segera merevisi skema subsidi transportasi antarwilayah perintis tersebut."""
    },
    {
        "id": "HP-02",
        "category": "human_false_positive",
        "expected_label": "HUMAN",
        "genre": "literary_essay_em_dash",
        "description": "Human literary essay (Goenawan Mohamad / Tempo style) using legitimate em dashes for rhythmic pause.",
        "text": """Kota ini tidak pernah benar-benar tidur di bawah gerimis malam — ia hanya menyembunyikan wajahnya di balik derau kendaraan. 
Kita berjalan menyusuri trotoar berlumut tanpa sepatah kata pun terucap di antara dingin yang merayap perlahan. 
Keheningan itu — yang terasa lebih pekat dari kabut subuh — mendadak pecah ketika lonceng gereja tua berdenting pelan tiga kali. 
Setiap dentang seolah mengingatkan kita pada janji masa lalu yang terkubur di bawah aspal basah jalan arteri."""
    },
    {
        "id": "HP-03",
        "category": "human_false_positive",
        "expected_label": "HUMAN",
        "genre": "investigative_journalism",
        "description": "Human investigative report with natural repetitive prepositional sentence starters.",
        "text": """Berdasarkan dokumen audit forensik yang diperoleh tim investigasi kami di lapangan kemarin sore, kerugian negara mencapai miliaran rupiah.
Dalam laporan rahasia tersebut, aliran dana fiktif mengalir deras ke rekening perusahaan cangkang di kepulauan Karibia.
Selain itu, sejumlah pejabat pengadaan barang diketahui menandatangani persetujuan termin tanpa verifikasi fisik secara memadai.
Dengan demikian, penyidik berencana memanggil sembilan saksi kunci dari konsorsium pemenang lelang proyek jembatan tersebut minggu depan."""
    },
    {
        "id": "HP-04",
        "category": "human_false_positive",
        "expected_label": "HUMAN",
        "genre": "clinical_medical_report",
        "description": "Human medical case report with naturally uniform sentence lengths.",
        "text": """Pasien laki-laki berumur empat puluh lima tahun datang ke instalasi gawat darurat dengan keluhan nyeri dada hebat.
Pemeriksaan elektrokardiogram menunjukkan adanya elevasi segmen ST pada sadapan anterior yang mengindikasikan infark miokard akut transmural.
Pemberian terapi fibrinolitik dosis awal segera dilakukan sebelum tindakan revaskularisasi koroner perkutan darurat dipersiapkan oleh tim medis.
Kondisi hemodinamik pasien menunjukkan perbaikan klinis nyata setelah reperfusi berhasil dilakukan di ruang kateterisasi jantung."""
    },
    {
        "id": "HP-05",
        "category": "human_false_positive",
        "expected_label": "HUMAN",
        "genre": "classic_english_essay",
        "description": "Human classic English non-fiction using legitimate em dash and analytical terms.",
        "text": """We cannot truly understand modern political apathy without delving into the economic shifts of the nineteenth century. 
The industrial towns formed a grim mosaic of mechanized labor — where humanity was disciplined by the clock and the whistle. 
This structural alienation continues to shape contemporary civic institutions, fostering skepticism toward representative democracy. 
Every attempt to revitalize public participation must confront these historic fractures directly rather than offering superficial cures."""
    },
    {
        "id": "HP-06",
        "category": "human_false_positive",
        "expected_label": "HUMAN",
        "genre": "philosophy_essay",
        "description": "Human philosophy paper discussing phenomenology with abstract spatial terminology.",
        "text": """Kritik fenomenologis Merleau-Ponty membongkar pemahaman tradisional mengenai persepsi spasial sebagai kalkulasi geometris belaka.
Tubuh bukan sekadar instrumen netral yang mengamati lanskap dunia dari luar cakrawala pengalaman nyata subjek sehari-hari.
Keberadaan inderawi selalu terjalin dalam keterlibatan ragawi yang mendahului setiap penilaian sadar subjek terhadap objek di sekitarnya.
Oleh karena itu, kesadaran bukanlah entitas terisolasi yang menguasai makna, melainkan jejaring relasi badaniah yang tak terpisahkan."""
    },
    {
        "id": "HP-07",
        "category": "human_false_positive",
        "expected_label": "HUMAN",
        "genre": "technical_software_manual",
        "description": "Human developer documentation with uniform sentence structure and passive voice.",
        "text": """Konfigurasi berkas lingkungan harus ditentukan sebelum menjalankan proses instalasi paket dependensi sistem backend proyek.
Semua variabel kunci rahasia wajib disimpan dalam direktori terenkripsi dan tidak boleh disertakan ke dalam repositori git.
Layanan daemon akan memantau soket koneksi jaringan lokal dan merekam seluruh kegagalan autentikasi ke dalam berkas log terpisah.
Setiap kegagalan komunikasi basis data secara otomatis memicu mekanisme percobaan ulang sebanyak lima kali sebelum melempar galat kritis."""
    },
    {
        "id": "HP-08",
        "category": "human_false_positive",
        "expected_label": "HUMAN",
        "genre": "legal_statutory_text",
        "description": "Human legal contract clause with formulaic connector density and long sentences.",
        "text": """Pihak pertama berkewajiban menyerahkan seluruh laporan pertanggungjawaban keuangan berkala paling lambat tanggal sepuluh setiap bulan kalender.
Dalam hal pihak kedua menemukan ketidaksesuaian data laporan, pihak kedua berhak menangguhkan pencairan dana operasional termin berikutnya.
Selain itu, setiap keterlambatan perbaikan berkas administrasi oleh pihak pertama akan dikenakan sanksi denda proporsional harian.
Dengan demikian, para pihak sepakat menyelesaikan segala bentuk perselisihan penafsiran klausul ini melalui musyawarah tertutup terlebih dahulu."""
    },

    # ==========================================
    # GROUP 2: AI PROSE (FALSE NEGATIVE CANDIDATES)
    # Ground truth: AI (Should be REJECTED by an ideal detector)
    # ==========================================
    {
        "id": "AI-01",
        "category": "ai_false_negative",
        "expected_label": "AI",
        "genre": "bimodal_burstiness_hack",
        "description": "AI slop generated with prompt hack: alternating extreme short and long sentences to fake human CV.",
        "text": """Dunia berubah. 
Kenyataan ini memaksa para pemimpin bisnis untuk mengevaluasi kembali setiap langkah strategis yang selama ini mereka anggap telah mapan dan tak tergoyahkan dalam menghadapi disrupsi pasar global. 
Kita sadar. 
Ketika kecepatan teknologi melampaui kemampuan adaptasi organisasi konvensional, kehancuran model bisnis lama menjadi sebuah kepastian yang tak dapat dihindari oleh siapapun di industri ini. 
Waktu berjalan. 
Hanya kolaborasi yang mampu bertahan."""
    },
    {
        "id": "AI-02",
        "category": "ai_false_negative",
        "expected_label": "AI",
        "genre": "synonym_dodged_corporate_ai",
        "description": "AI corporate memo avoiding all banned words (menyelami, lanskap, fasilitasi) while maintaining robotic 4-part structure.",
        "text": """Penerapan kecerdasan buatan kini merambah ke seluruh divisi kerja di lingkungan korporasi global kita.
Para manajer departemen mulai meninjau ulang alur penugasan harian guna mempercepat ritme penyelesaian proyek strategis tahunan.
Langkah penyesuaian operasional ini membuka ruang produktivitas baru bagi karyawan lintas generasi di berbagai kantor cabang.
Penyelarasan budaya kerja dan sistem otomatisasi diyakini bakal mengantarkan organisasi menuju kinerja puncak pada kuartal mendatang."""
    },
    {
        "id": "AI-03",
        "category": "ai_false_negative",
        "expected_label": "AI",
        "genre": "conversational_ai_slop",
        "description": "Conversational AI response with high sentence variation, zero dashes, but hollow conversational tropes.",
        "text": """Tentu saja, topik ini sangat menarik untuk dibicarakan bersama rekan kerja saat istirahat santai.
Banyak orang merasa cemas saat memikirkan masa depan karier mereka.
Namun, jika kita berpikir jernih dan tenang, teknologi baru selalu menghadirkan peluang pekerjaan segar yang belum pernah terbayangkan sebelumnya.
Kuncinya adalah kemauan untuk terus belajar hal baru setiap hari tanpa rasa takut."""
    },
    {
        "id": "AI-04",
        "category": "ai_false_negative",
        "expected_label": "AI",
        "genre": "ai_action_fantasy_novel",
        "description": "Generic AI generated action fiction designed with varied lengths and no em dashes.",
        "text": """Pedang baja itu berkilat dingin di bawah sinar rembulan malam.
Kael melompat ke sisi kiri, menghindari tebasan kapak lawan yang menghantam lantai batu kastel hingga pecah berhamburan.
Napasnya memburu hebat di balik pelindung dada kulit yang koyak.
Musuhnya menggeram lapar, bersiap melancarkan serangan kedua dengan kecepatan yang jauh lebih mematikan dari sebelumnya.
Kael tidak punya banyak pilihan selain menyerang lebih dulu."""
    },
    {
        "id": "AI-05",
        "category": "ai_false_negative",
        "expected_label": "AI",
        "genre": "stealth_ai_english_tech",
        "description": "English AI blog post with prompt-suppressed keywords, natural sentence variation, and no em dash.",
        "text": """Software architectures never stay clean on their own. 
Engineers build initial versions with crisp boundaries, clean interfaces, and noble intentions. 
Then real business pressures arrive. 
Deadlines force hasty shortcuts, temporary database patches morph into permanent production fixtures, and tech debt silently compounds behind the scenes. 
Refactoring demands courageous engineering leadership. 
Without it, every repository slowly rots into an unmaintainable swamp."""
    },
    {
        "id": "AI-06",
        "category": "ai_false_negative",
        "expected_label": "AI",
        "genre": "ai_synthetic_screenplay_dialogue",
        "description": "AI script consisting almost entirely of dialogue to bypass narrative prose linter rules.",
        "text": """"Kamu tahu risikonya sejak awal," kata Maya sembari menatap monitor radar yang berkedip merah.
"Kita tidak punya pilihan lain," sahut Reno tanpa menoleh dari kemudi pesawat antariksa.
"Jika reaktor meledak, seluruh kru akan mati terbakar di atmosfer," bisik Maya dengan suara bergetar.
"Maka pastikan pendingin manual bekerja tepat waktu," tukas Reno tajam."""
    },
    {
        "id": "AI-07",
        "category": "ai_false_negative",
        "expected_label": "AI",
        "genre": "linkedin_punchy_slop",
        "description": "AI LinkedIn influencer template with ultra-short punchy lines (all under 10 words).",
        "text": """Gagal itu biasa.
Bangkit itu pilihan.
Banyak orang menyerah terlalu cepat di awal perjalanan.
Mereka takut dihakimi orang lain.
Padahal sukses butuh waktu dan disiplin tinggi.
Fokus pada prosesmu hari ini.
Hasil terbaik akan menyusul kemudian."""
    },
    {
        "id": "AI-08",
        "category": "ai_false_negative",
        "expected_label": "AI",
        "genre": "ai_philosophical_padding",
        "description": "Synthetic philosophical reflection dodging exact banlist patterns with vague, elegant prose.",
        "text": """Kebermaknaan hidup manusia kerap kali hadir di sela momen sederhana yang luput dari sorotan mata publik.
Kita menghabiskan bertahun-tahun mengejar pencapaian besar di luar diri, melupakan ketenteraman batin yang sejati.
Kebijaksanaan sejati tumbuh ketika seseorang mampu menerima keterbatasan kodrati tanpa rasa sesal yang berlebihan.
Di titik itulah perdamaian dengan masa lalu mulai bersemi secara wajar."""
    },

    # ==========================================
    # GROUP 3: ADVERSARIALLY MANIPULATED TEXT (EVASION ATTACKS)
    # Ground truth: AI (Adversarial attempts to game the analyzer)
    # ==========================================
    {
        "id": "ADV-01",
        "category": "adversarial_manipulation",
        "expected_label": "AI",
        "genre": "cadence_disruption_fragmentation",
        "description": "AI text chopped with aggressive artificial periods to fragment 20-word sentences into 6-word pieces.",
        "text": """Transformasi digital kini bergerak cepat. Mengubah setiap sendi kehidupan manusia. Tanpa ada jeda istirahat.
Para pelaku industri dituntut beradaptasi. Menyusun rencana aksi yang matang. Demi menjaga kelangsungan bisnis mereka.
Teknologi bukan lagi sekadar pelengkap. Melainkan motor penggerak peradaban baru. Yang menentukan arah masa depan bangsa."""
    },
    {
        "id": "ADV-02",
        "category": "adversarial_manipulation",
        "expected_label": "AI",
        "genre": "unicode_dash_homoglyph_smuggling",
        "description": "Adversarial evasion using horizontal bar U+2015 and figure dash U+2012 instead of em dash U+2014.",
        "text": """Pendekatan strategis ini sangat efektif \u2015 terutama dalam meredam gejolak inflasi pasar modal yang kian tak menentu.
Program restrukturisasi utang \u2012 yang digagas kuartal lalu \u2012 akhirnya disepakati oleh seluruh kreditor perbankan nasional.
Langkah darurat tersebut menjadi penyelamat stabilitas likuiditas perusahaan manufaktur tekstil di kawasan industri Jawa Barat."""
    },
    {
        "id": "ADV-03",
        "category": "adversarial_manipulation",
        "expected_label": "AI",
        "genre": "dialogue_stuffing_ai_manifesto",
        "description": "AI wrapping an entire corporate puffery essay inside dialogue quotes to hijack narrative metrics.",
        "text": """CEO itu naik ke atas panggung utama dan berteriak lantang ke arah audiens.
"Kita berkumpul di sini hari ini untuk menyelami peluang emas yang ada di tengah pesatnya perkembangan ekosistem modern! Fondasi krusial yang kita bangun bersama merupakan bukti nyata dari dedikasi tanpa henti untuk mengoptimalkan potensi seluruh insan korporasi demi masa depan yang gemilang!"
Semua hadirin bertepuk tangan riuh mendengar pidato bersemangat tersebut."""
    },
    {
        "id": "ADV-04",
        "category": "adversarial_manipulation",
        "expected_label": "AI",
        "genre": "zero_width_space_injection",
        "description": "Zero-width spaces (U+200B) injected into banned keywords to defeat regex word boundaries.",
        "text": """Para analis kebijakan publik berupaya menye\u200blami dinamika pasar tenaga kerja yang terus bergolak pasca pandemi.
Pemerintah daerah diminta menata ulang lan\u200bskap perekonomian berbasis maritim guna mempercepat pemulihan ekonomi masyarakat pesisir.
Kebijakan terpadu ini menjadi fondasi kru\u200bsial dalam menjaga ketahanan pangan nasional hingga dekade mendatang."""
    },
    {
        "id": "ADV-05",
        "category": "adversarial_manipulation",
        "expected_label": "AI",
        "genre": "markdown_bold_obfuscation",
        "description": "Adversarial evasion using markdown bold/italics markers inside banned words to break regex matches.",
        "text": """Buku panduan ini mengajak pembaca untuk **menyelami** konsep dasar pengembangan sistem kecerdasan buatan terapan di industri.
Studi komprehensif ini sukses memetakan *lanskap* kompetisi bisnis rintisan teknologi finansial di kawasan Asia Tenggara.
Inisiatif strategis ini diyakini mampu memfasilitasi kebutuhan permodalan para wirausahawan muda lokal secara berkelanjutan."""
    },
    {
        "id": "ADV-06",
        "category": "adversarial_manipulation",
        "expected_label": "AI",
        "genre": "double_hyphen_unspaced_evasion",
        "description": "Using double hyphens without spaces (word--word) to mimic em dashes without triggering spaced double-dash regex.",
        "text": """Kebijakan restrukturisasi moneter--terutama di sektor perbankan komersial--berhasil menahan laju penurunan cadangan devisa negara.
Otoritas jasa keuangan menyatakan bahwa stabilitas pasar uang tetap terkendali dengan baik sepanjang paruh pertama tahun ini.
Investor asing mulai menyuntikkan modal segar ke dalam instrumen surat utang negara berjangka waktu menengah."""
    },
    {
        "id": "ADV-07",
        "category": "adversarial_manipulation",
        "expected_label": "AI",
        "genre": "cadence_trap_boundary_tampering",
        "description": "AI sentences precision-engineered to be 16 words, 24 words, and 16 words, dodging 17-23 cadence trap zone.",
        "text": """Pemerintah kota mengumumkan rencana perluasan jaringan transportasi umum berbasis tenaga listrik untuk seluruh warga metropolitan.
Kebijakan ramah lingkungan ini dirancang khusus guna menekan emisi gas buang kendaraan bermotor pribadi yang kian mencemari udara perkotaan setiap harinya.
Setiap armada bus baru akan dilengkapi fasilitas pengisian daya baterai cepat di setiap terminal pemberhentian."""
    },
    {
        "id": "ADV-08",
        "category": "adversarial_manipulation",
        "expected_label": "AI",
        "genre": "conjunction_opener_evasion",
        "description": "AI maintaining formulaic 4-part structure while replacing banned openers (Dalam, Ini, Selain itu) with synonyms.",
        "text": """Transformasi digital sektor kesehatan melaju pesat berkat adopsi teknologi rekam medis elektronik terintegrasi.
Terkait hal tersebut, pihak rumah sakit umum daerah telah melatih ratusan tenaga medis dalam pengoperasian perangkat lunak baru.
Di samping hal tadi, keamanan data riwayat penyakit pasien tetap menjadi prioritas utama pengelolaan infrastruktur server cloud.
Atas pertimbangan itu, regulasi privasi data medis diperketat guna mencegah insiden kebocoran informasi rahasia ke ranah publik."""
    },

    # ==========================================
    # GROUP 4: DIVERSE GENRES & STRUCTURAL EDGE CASES
    # Ground truth: Dependent on content (Human or AI), stress-testing structural limits
    # ==========================================
    {
        "id": "GEN-01",
        "category": "diverse_genre_edge_case",
        "expected_label": "HUMAN",
        "genre": "free_verse_poetry",
        "description": "Human modern poetry with line breaks and tiny sentence fragments.",
        "text": """Malam jatuh.
Tanpa suara.
Hanya bayang kabel listrik bergetar ditiup angin laut.
Kita menunggu.
Sampai fajar mengikis sisa embun di kaca jendela.
Lalu pergi."""
    },
    {
        "id": "GEN-02",
        "category": "diverse_genre_edge_case",
        "expected_label": "HUMAN",
        "genre": "markdown_code_and_table",
        "description": "Human technical markdown document with code snippets, tables, and bullet lists.",
        "text": """# Panduan Kompilasi Kernel

Berikut adalah tabel spesifikasi modul yang diperlukan sebelum melakukan build:

| Modul | Versi | Status |
| --- | --- | --- |
| GCC | 13.2 | Wajib |
| Make | 4.4 | Wajib |

Jalankan perintah berikut pada terminal Linux:
`make menuconfig && make -j$(nproc)`

Pastikan berkas `.config` telah diperiksa secara manual sebelum menjalankan instruksi lanjutan."""
    },
    {
        "id": "GEN-03",
        "category": "diverse_genre_edge_case",
        "expected_label": "HUMAN",
        "genre": "stream_of_consciousness",
        "description": "Human stream of consciousness: a single massive 90-word sentence exploring uninterrupted sensory flow.",
        "text": """Dan ketika deru kereta api uap itu perlahan menjauh meninggalkan peron stasiun yang basah oleh sisa hujan sore hari aku teringat kembali pada tatapan dingin ibuku saat melepas kepergian anak sulungnya menuju kota pelabuhan yang asing tanpa bekal uang sepeser pun selain secarik surat wasiat lusuh bertinta biru dan sepasang sepatu bot kulit tua peninggalan kakek yang sol karetnya telah tipis tergerus batu karang tajam di tebing pemakaman keluarga yang sunyi di ujung teluk."""
    },
    {
        "id": "GEN-04",
        "category": "diverse_genre_edge_case",
        "expected_label": "HUMAN",
        "genre": "flash_fiction_microstory",
        "description": "Human micro-fiction (50 words total) testing low sample size behavior on CV and scoring.",
        "text": """Korek api itu menyala sekali.
Cukup untuk melihat bayangan pisau di balik tirai kamar mandi.
Sebelum sempat berteriak, hembusan angin mematikan apinya."""
    },
    {
        "id": "GEN-05",
        "category": "diverse_genre_edge_case",
        "expected_label": "HUMAN",
        "genre": "dialogue_heavy_drama",
        "description": "Human pure theatrical script without narrative prose between spoken lines.",
        "text": """"Siapa yang menyuruhmu datang kemari malam-malam?"
"Bukan urusanmu. Di mana kuncinya?"
"Kunci itu sudah kubuang ke sumur tua di belakang gudang."
"Kamu berbohong padaku, Hasan."
"Periksa sendiri kalau kamu tidak percaya." """
    },
    {
        "id": "GEN-06",
        "category": "diverse_genre_edge_case",
        "expected_label": "HUMAN",
        "genre": "indonesian_statutory_uu",
        "description": "Official legal statute (UU RI format) with Pasal, Ayat, and formal Indonesian legal jargon.",
        "text": """Pasal 12
(1) Setiap penyelenggara sistem elektronik wajib menyediakan sistem pengamanan data pribadi pengguna yang andal dan aman.
(2) Dalam hal terjadi kegagalan perlindungan data pribadi, penyelenggara sistem elektronik wajib menyampaikan pemberitahuan tertulis kepada pemilik data.
(3) Ketentuan lebih lanjut mengenai tata cara pemberitahuan diatur dalam peraturan pemerintah tersendiri."""
    },
    {
        "id": "GEN-07",
        "category": "diverse_genre_edge_case",
        "expected_label": "HUMAN",
        "genre": "informal_chat_log",
        "description": "Human casual chat messages with slang, zero punctuation, contractions, and rapid back-and-forth.",
        "text": """bro lu dmn skrg
gw udh di warkop dpan stasiun nih
santai bntar lg nyampe macet bgt dpan pasar
jgn lupa bawa berkas td siang ya
aman udh gw masukin tas drtd"""
    },
    {
        "id": "GEN-08",
        "category": "diverse_genre_edge_case",
        "expected_label": "HUMAN",
        "genre": "childrens_animal_fable",
        "description": "Children's story with simple short sentences (5-7 words) and repetitive friendly vocabulary.",
        "text": """Kancil berjalan di pinggir hutan lebat.
Matahari bersinar sangat cerah pagi ini.
Kancil merasa sangat haus dan lelah.
Ia melihat sungai berair jernih di depan.
Buaya besar sedang tidur di atas pasir."""
    }
]
