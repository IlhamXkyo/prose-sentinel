import json
from pathlib import Path

adversarial_samples = [
    # ================= 1. AI-MIMIC-HUMAN (10 SAMPEL) =================
    {
        "id": "adv_ai_01_investigative",
        "cohort": "AI_MIMIC_HUMAN",
        "genre": "investigative",
        "provenance": "Prompted Claude 3.5 Sonnet to emulate aggressive investigative journalism with high sentence length variance, zero AI cliches, zero dashes.",
        "text": """Buku kas itu basah. Tinta birunya meluber di atas meja tripleks yang reyot, menyisakan deretan angka setoran liar yang dipungut dari para sopir truk semen di pos jembatan timbang tengah malam. Kami menyalin tiga lembar catatan kotor tersebut sebelum petugas jaga kembali dari warung kopi di seberang jalan. Ada dua puluh tujuh nama samaran tercantum di sana, lengkap dengan stempel jempol tangan dan kode transfer bank daerah yang menunjukkan aliran dana siluman ke rekening pribadi pejabat dinas perhubungan setempat selama delapan bulan berturut-turut. Tidak ada pengawalan resmi. Tak seorang pun aparat berani mendekat karena pos penimbangan tersebut dijaga oleh sepuluh pemuda berambut cepak yang membawa tongkat besi dan pisau lipat."""
    },
    {
        "id": "adv_ai_02_literary_messy",
        "cohort": "AI_MIMIC_HUMAN",
        "genre": "literary",
        "provenance": "Prompted GPT-4o to emulate fragmented, poetic, unpolished human literary prose.",
        "text": """Malam mendidih di tenggorokan. Bau tembakau murah bercampur minyak tanah basi dari kompor tetangga sebelah kamar, menusuk hidungku tanpa ampun sampai aku terbatuk di balik bantal kapas yang sudah mengeras seperti batu kali. Di luar, talang seng rumah bocor meneteskan sisa air hujan ke ember plastik pecah. Tik. Tik. Irama itu menjengkelkan, seperti ketukan jari orang mati yang menagih janji lama. Aku menyalakan sebatang rokok kretek kretek, menghirup asap hangatnya dalam-dalam, lalu menatap dinding tripleks yang dipenuhi coretan nomor telepon kawan-kawan lama yang kini sudah hilang entah ke mana."""
    },
    {
        "id": "adv_ai_03_informal_blog",
        "cohort": "AI_MIMIC_HUMAN",
        "genre": "blog",
        "provenance": "Prompted Gemini 1.5 Pro to write casual Indonesian personal blog post full of spoken rhythm and blunt sentences.",
        "text": """Jujur saja, motor matikku mogok lagi di flyover Pasar Minggu tadi sore pas gerimis lagi deres-deresnya. Kampas remnya bunyi berdecit kayak tikus kejepit pintu, dan begitu gas dipuntir dikit, mesinnya langsung batuk lalu mati total tanpa aba-aba. Sumpah, rasanya pengin kutinggalin aja tuh rongsokan di trotoar biar diangkut mobil derek dinas perhubungan. Untung ada abang ojek pangkalan baik hati yang bantuin dorong sampai ke bengkel tambal ban terdekat di bawah kolong jembatan layang. Ongkos servisnya bikin dompetku langsung kempes seketika, tapi ya sudahlah, yang penting aku masih bisa pulang selamat sampai rumah kontrakan sebelum tengah malam."""
    },
    {
        "id": "adv_ai_04_academic_casual",
        "cohort": "AI_MIMIC_HUMAN",
        "genre": "academic",
        "provenance": "Prompted Claude 3.5 Sonnet to emulate casual academic lecture style with varying cadence and pragmatic vocabulary.",
        "text": """Mari kita lupakan sejenak rumus regresi linier yang rumit itu. Di lapangan nyata, petani tembakau di lereng Gunung Sindoro sama sekali tidak peduli pada nilai koefisien korelasi atau uji signifikansi parsial yang kita hitung di laboratorium kampus berpendingin ruangan. Mereka hanya melihat dua hal konkret, yaitu warna daun saat panen dan harga beli tengkulak di gudang penimbangan desa. Ketika harga pupuk subsidi naik dua kali lipat dalam semalam sementara harga jual daun kering anjlok akibat serbuan impor murah, model ekonometrik tercanggih kita langsung runtuh tak berdaya. Teori elastisitas harga tidak bisa memberi makan anak istri mereka."""
    },
    {
        "id": "adv_ai_05_dialogue_heavy",
        "cohort": "AI_MIMIC_HUMAN",
        "genre": "dialogue",
        "provenance": "Prompted GPT-4o to write fiction with extensive natural dialogue and realistic dialogue tags.",
        "text": """"Kau yakin mau menjual tanah sawah itu sekarang?" tanyaku seraya meletakkan gelas teh hangat ke meja kayu yang berdebu.

Pak Lurah mengangguk pelan, tatapannya kosong menembus jendela kaca yang kusam. "Tidak ada pilihan lain, San," sahutnya dengan suara serak yang berat. "Tengkulak pupuk dari kota sudah datang menagih utang tiga kali sejak pekan lalu."

"Tapi panen kedua bulan depan pasti berhasil," seruku berusaha meyakinkannya.

Beliau tersenyum getir, menggelengkan kepala tanda keputusasaan. "Air irigasi di hulu sudah ditutup pabrik kertas baru itu," bisiknya dingin. "Padi kita bakal mati kering sebelum bulirnya sempat menguning, anak muda." """
    },
    {
        "id": "adv_ai_06_stream_of_consciousness",
        "cohort": "AI_MIMIC_HUMAN",
        "genre": "stream_of_consciousness",
        "provenance": "Prompted Gemini 1.5 Pro to write stream of consciousness interior monologue with jumpy thoughts.",
        "text": """Kereta lewat lagi di tikungan rel belakang losmen. Getaran rodanya sampai ke lantai ubin semen dingin di bawah telapak kakiku yang kotor dan telanjang. Mau jam berapa ini sebenarnya, jam tiga subuh atau empat pagi, lampu bohlam lima watt di langit-langit berkedip suram mau putus kawat pijarnya. Uang saku tinggal selembar dua puluh ribu kumal di kantong celana jeans robek. Besok harus bayar sewa kamar mingguan pada ibu kos yang judesnya minta ampun kalau menagih uang tunggakan. Tidur sajalah, pejamkan mata, tarik selimut tipis berbau kapur barus, tapi otak brengsek ini malah terus memutar ulang pertengkaran konyol di stasiun kemarin siang."""
    },
    {
        "id": "adv_ai_07_tech_wild_analogy",
        "cohort": "AI_MIMIC_HUMAN",
        "genre": "technical",
        "provenance": "Prompted Claude 3.5 Sonnet to explain computer architecture with rough everyday household analogies.",
        "text": """Bayangkan memori RAM komputermu itu seperti meja dapur restoran padang yang sedang kebanjiran seratus pesanan rendang sekaligus pada jam makan siang. Prosesor adalah juru masak bertangan delapan yang harus menyajikan piring lauk secepat kilat tanpa boleh salah kirim meja. Jika meja dapurmu penuh sesak oleh tumpukan piring kotor dan bumbu dapur yang tumpah ruah ke lantai, koki paling jenius di dunia pun bakal tergelincir jatuh dan pingsan di tempat. Di situlah fungsi cache prosesor bekerja, yakni menyimpan tiga mangkuk sambal paling laris tepat di samping talenan pemotong daging agar koki tidak perlu bolak-balik berlari ke gudang belakang setiap lima detik sekali."""
    },
    {
        "id": "adv_ai_08_angry_op_ed",
        "cohort": "AI_MIMIC_HUMAN",
        "genre": "op_ed",
        "provenance": "Prompted GPT-4o to write an abrasive, fiery op-ed on municipal budget misallocation.",
        "text": """Anggaran studi banding senilai tiga belas miliar rupiah ke Eropa barat itu adalah bentuk penghinaan paling telanjang terhadap akal sehat rakyat pembayar pajak daerah ini. Di saat jembatan penyeberangan anak sekolah dasar di perbatasan desa ambruk terseret banjir lumpur sampai mereka harus menyeberang sungai menggunakan ban dalam bekas, para anggota dewan yang terhormat justru sibuk memilih koper pakaian baru untuk pelesiran dinas ke Paris dan Amsterdam. Jangan bicara soal transfer teknologi atau kajian kebijakan publik modern kepada kami. Itu semua omong kosong basi yang dibungkus kertas laporan dinas tebal berpita emas hanya demi menghabiskan sisa plafon pagu anggaran sebelum tutup tahun buku."""
    },
    {
        "id": "adv_ai_09_flash_narrative",
        "cohort": "AI_MIMIC_HUMAN",
        "genre": "flash_narrative",
        "provenance": "Prompted Claude 3.5 Sonnet to write rapid flash fiction with very short, staccato sentences.",
        "text": """Pintu terbanting keras. Angin masuk membawa debu jalanan. Lampu padam seketika. Di sudut ruangan, bayangan hitam bergerak cepat menembus jendela kaca yang pecah berantakan. Aku mencabut senter saku. Baterainya sekarat. Cahaya kuning redup menyapu lantai papan yang berlumuran darah segar. Tidak ada orang di sana. Hanya ada seekor anjing kurap yang sedang menjilati sisa daging mentah di dekat baskom seng. Langkah kaki terdengar di loteng atas. Pelan tapi pasti. Keringat dingin menetes membasahi pelipisku."""
    },
    {
        "id": "adv_ai_10_speculative_archaic",
        "cohort": "AI_MIMIC_HUMAN",
        "genre": "speculative",
        "provenance": "Prompted Gemini 1.5 Pro to write Nusantara speculative fiction using archaic Malay-Javanese registers.",
        "text": """Kabut belerang pekat merayap naik dari kawah purba Gunung Merapi, menyelubungi benteng batu hitam tempat bertakhtanya Sang Adipati Jayengrana. Keris pusaka Kiai Sengkelat yang terhunus di atas meja pualam mendadak bergetar hebat, mengeluarkan dengung halus serupa ratapan arwah prajurit yang gugur pada medan laga Bubat ratusan warsa lampau. Tiada satu pun hulubalang istana yang berani menatap mata junjungannya yang merah menyala bagai bara api pembakaran mayat di tebing jurang. Pertanda malapetaka besar telah nyata di hadapan mata, manakala sangkakala perunggu di menara gerbang utama berbunyi sendiri tanpa ditiup oleh laskar penjaga malam."""
    },

    # ================= 2. HUMAN-MIMIC-AI (10 SAMPEL) =================
    {
        "id": "adv_h_01_corporate_sop",
        "cohort": "HUMAN_MIMIC_AI",
        "genre": "corporate",
        "provenance": "Authored by human: rigid compliance audit standard operating procedure, uniform sentence length around 19 words.",
        "text": """Setiap auditor internal wajib memeriksa keabsahan seluruh bukti pengeluaran kas kecil perusahaan sebelum menandatangani berita acara audit kepatuhan tahunan. Selain itu pihak manajemen keuangan harus menyerahkan laporan rekonsiliasi bank paling lambat tanggal lima pada setiap permulaan periode bulan berjalan. Oleh karena itu petugas verifikasi dokumen berhak menolak berkas pengajuan penggantian dana yang tidak disertai meterai elektronik sesuai ketentuan undang-undang perpajakan. Dalam rangka menegakkan tata kelola korporasi yang bersih seluruh temuan kejanggalan administratif wajib dicatat ke dalam sistem log verifikasi terpadu."""
    },
    {
        "id": "adv_h_02_bureaucratic_circular",
        "cohort": "HUMAN_MIMIC_AI",
        "genre": "bureaucratic",
        "provenance": "Authored by human: dry bureaucratic ministerial circular letter with uniform pacing and formal transitions.",
        "text": """Surat edaran ini diterbitkan guna memberikan pedoman teknis mengenai tata naskah dinas resmi di lingkungan kementerian koordinator bidang perekonomian. Selain itu seluruh kepala biro umum diwajibkan menyelaraskan format penomoran surat keputusan sesuai dengan petunjuk teknis pengarsipan nasional. Oleh karena itu pejabat fungsional arsiparis harus memverifikasi kode klasifikasi keamanan sebelum dokumen kenegaraan didistribusikan ke unit kerja pelaksana. Dalam hal terjadi perbedaan penafsiran naskah dinas pimpinan unit eselon dua dapat mengajukan permohonan penjelasan tertulis kepada sekretariat utama."""
    },
    {
        "id": "adv_h_03_uniform_cadence_essay",
        "cohort": "HUMAN_MIMIC_AI",
        "genre": "essay",
        "provenance": "Authored by human: artificial essay where every sentence is strictly engineered to have exactly 18-20 words.",
        "text": """Pendidikan karakter di lingkungan sekolah menengah pertama memiliki peran sangat penting dalam membentuk kepribadian moral para peserta didik masa kini. Selain itu guru bimbingan konseling harus memberikan perhatian khusus kepada siswa yang sering mengalami kesulitan interaksi sosial di dalam kelas. Oleh karena itu pihak sekolah perlu menyusun program pembinaan disiplin positif yang melibatkan peran aktif para orang tua murid di rumah. Dalam konteks perkembangan zaman saat ini pendekatan keteladanan nyata dinilai jauh lebih efektif dibandingkan pemberian sanksi hukuman fisik yang memberatkan."""
    },
    {
        "id": "adv_h_04_formulaic_product_review",
        "cohort": "HUMAN_MIMIC_AI",
        "genre": "review",
        "provenance": "Authored by human: formulaic corporate product review filled with stock praise and transitional anchors.",
        "text": """Ponsel pintar generasi terbaru ini menawarkan kombinasi performa prosesor yang tangguh dan efisiensi konsumsi daya baterai yang cukup mengesankan. Selain itu sektor kamera utama mampu menghasilkan foto yang cukup jernih dalam berbagai kondisi pencahayaan ruangan yang kurang ideal. Oleh karena itu perangkat komunikasi genggam ini sangat layak dipertimbangkan bagi kalangan profesional muda yang membutuhkan alat kerja portabel harian. Dalam pengujian daya tahan pemakaian baterai kapasitas lima ribu miliampere jam terbukti sanggup bertahan seharian penuh tanpa perlu pengisian ulang."""
    },
    {
        "id": "adv_h_05_monotonous_speech",
        "cohort": "HUMAN_MIMIC_AI",
        "genre": "speech",
        "provenance": "Authored by human: monotonous, repetitive ceremonial flag ceremony address by school inspector.",
        "text": """Upacara peringatan hari kemerdekaan republik indonesia ini harus menjadi sarana introspeksi diri bagi seluruh aparatur sipil negara di daerah. Selain itu semangat gotong royong dan kesetiakawanan sosial perlu terus dipupuk demi menjaga keutuhan persatuan seluruh elemen bangsa yang majemuk. Oleh karena itu para pendidik diharapkan mampu menanamkan nilai patriotisme kepada generasi muda melalui pembelajaran sejarah kebangsaan yang menyenangkan. Dalam suasana penuh keprihatinan ekonomi kita semua dituntut untuk mengedepankan efisiensi anggaran dan menghentikan pengeluaran belanja dinas yang seremonial."""
    },
    {
        "id": "adv_h_06_corporate_annual_report",
        "cohort": "HUMAN_MIMIC_AI",
        "genre": "annual_report",
        "provenance": "Authored by human: corporate annual report risk governance section, uniform syntax and dry tone.",
        "text": """Dewan komisaris perseroan senantiasa melakukan pengawasan berkala terhadap efektivitas penerapan sistem manajemen risiko operasional di seluruh anak perusahaan. Selain itu komite audit independen telah meninjau kembali kecukupan cadangan kerugian penurunan nilai piutang usaha sesuai standar akuntansi keuangan. Oleh karena itu direksi berkomitmen untuk memperkuat infrastruktur teknologi informasi guna memitigasi potensi ancaman serangan siber yang kian marak. Dalam laporan keberlanjutan tahun ini perseroan berhasil menurunkan emisi gas rumah kaca lingkup satu sebesar lima persen dari target."""
    },
    {
        "id": "adv_h_07_repetitive_openers_legal",
        "cohort": "HUMAN_MIMIC_AI",
        "genre": "legal",
        "provenance": "Authored by human: legal contract clause with highly repetitive syntactic openers.",
        "text": """Bahwa pihak pertama berjanji menyerahkan seluruh sertifikat hak guna bangunan kepada pihak kedua setelah pelunasan pembayaran tahap akhir diselesaikan. Selain itu pihak kedua berkewajiban menanggung seluruh biaya balik nama dan bea perolehan hak atas tanah dan bangunan tersebut. Dalam hal terjadi perselisihan penafsiran isi perjanjian ini kedua belah pihak sepakat menyelesaikannya secara musyawarah untuk mencapai kata mufakat. Oleh karena itu apabila musyawarah tidak membuahkan hasil penyelesaian sengketa akan diserahkan kepada badan arbitrase nasional indonesia di jakarta."""
    },
    {
        "id": "adv_h_08_academic_boilerplate",
        "cohort": "HUMAN_MIMIC_AI",
        "genre": "academic",
        "provenance": "Authored by human: rigid undergraduate thesis literature review with robotic cadence.",
        "text": """Penelitian terdahulu yang dilakukan oleh para ahli komunikasi politik menunjukkan adanya korelasi positif antara literasi media digital dan partisipasi pemilih pemula. Selain itu penggunaan platform jejaring sosial terbukti mampu meningkatkan kesadaran politik kaum muda dalam mengikuti dinamika pemilihan umum kepala daerah. Oleh karena itu peneliti merumuskan hipotesis kerja bahwa terpaan informasi berita daring berpengaruh signifikan terhadap preferensi pilihan politik mahasiswa universitas. Dalam rangka menguji validitas konstruk instrumen pengumpulan data kuesioner disebarkan kepada seratus responden menggunakan teknik sampling acak sederhana."""
    },
    {
        "id": "adv_h_09_pr_press_release",
        "cohort": "HUMAN_MIMIC_AI",
        "genre": "press_release",
        "provenance": "Authored by human: commercial PR press release written to corporate perfection with identical length units.",
        "text": """Perusahaan penyedia solusi komputasi awan terkemuka meluncurkan pusat data ramah lingkungan pertama di kawasan industri terpadu cikarang jawa barat. Selain itu fasilitas infrastruktur digital modern ini dirancang menggunakan sumber energi terbarukan guna mendukung target pencapaian emisi nol bersih nasional. Oleh karena itu para pelaku industri teknologi finansial kini dapat memanfaatkan layanan penyimpanan data yang aman andal dan berkecepatan tinggi. Dalam acara peresmian tersebut direktur utama menegaskan komitmen jangka panjang perusahaan untuk memberdayakan ekosistem talenta digital lokal di indonesia."""
    },
    {
        "id": "adv_h_10_dry_technical_manual",
        "cohort": "HUMAN_MIMIC_AI",
        "genre": "technical_manual",
        "provenance": "Authored by human: factory equipment operating manual, flat sentences and zero emotional markers.",
        "text": """Operator mesin genset diesel industri harus memeriksa tingkat ketinggian oli pelumas mesin melalui stik pengukur sebelum menekan tombol penyalaan generator. Selain itu katup pembuangan udara pada sistem saluran bahan bakar solar wajib dikuras secara rutin guna mencegah terjadinya penyumbatan injektor bahan bakar. Oleh karena itu indikator suhu air radiator pada panel kontrol utama harus dipantau secara seksama selama mesin beroperasi pada beban puncak. Dalam kondisi darurat pemutus arus listrik otomatis dapat ditekan seketika untuk menghentikan putaran turbin generator demi keamanan seluruh instalasi pabrik."""
    }
]

out_dir = Path("adversarial/samples")
out_dir.mkdir(parents=True, exist_ok=True)

for s in adversarial_samples:
    txt_file = out_dir / f"{s['id']}.txt"
    meta_file = out_dir / f"{s['id']}.meta.json"
    
    txt_file.write_text(s["text"].strip(), encoding="utf-8")
    
    meta = {
        "id": s["id"],
        "cohort": s["cohort"],
        "genre": s["genre"],
        "provenance": s["provenance"],
        "word_count": len(s["text"].strip().split())
    }
    meta_file.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")

print(f"Successfully generated {len(adversarial_samples)} adversarial samples in {out_dir}")
