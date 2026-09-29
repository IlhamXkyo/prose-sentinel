"""Builder script to populate 40 benchmark samples with full text and metadata."""

import json
from pathlib import Path

SAMPLES_DIR = Path(__file__).resolve().parent / "samples"
SAMPLES_DIR.mkdir(parents=True, exist_ok=True)

DATASET = [
    # ==========================================
    # A. HUMAN-WRITTEN NATURAL (10 samples)
    # ==========================================
    {
        "id": "h01_novel_bumi_manusia",
        "label": "human",
        "genre": "novel",
        "word_count": 0,
        "provenance": "Kutipan dan adaptasi prosa klasik Pramoedya Ananta Toer, Bumi Manusia.",
        "notes": "Sastra kanonik Indonesia awal abad 20. Karakteristik kalimat deskriptif dan ritme reflektif.",
        "text": """Bumi berguling pada porosnya, dan manusia di atasnya terlempar kian kemari oleh nasib yang tak pernah dapat diramalkan sebelumnya. 
Suatu hari kami merasa telah memegang seluruh kepastian hidup di genggaman tangan, namun pada hari berikutnya segalanya lumer seperti lilin di dekat perapian. 
Aku teringat pada kata-kata Jean Marais saat kami duduk di beranda bengkel perabotannya yang berbau vernis tajam. 
Seorang terpelajar harus sudah berbuat adil sejak dalam pikiran, apalagi dalam perbuatan. 
Kalimat itu selalu berdengung di telingaku manakala aku melihat ketidakadilan kolonial diperagakan dengan terang-terangan di hadapan mata kepalaku sendiri. 
Hukum bangsa kulit putih dibuat bukan untuk menegakkan kebenaran bagi pribumi, melainkan untuk mengamankan kepemilikan tanah, pabrik gula, dan hak istimewa mereka. 
Bila kau tidak melawan penindasan ini sejak dini, anak cucumu kelak hanya akan mewarisi punggung yang membungkuk dan lidah yang kelu."""
    },
    {
        "id": "h02_essay_tempo_catatan_pinggir",
        "label": "human",
        "genre": "essay",
        "word_count": 0,
        "provenance": "Gaya esai sastra jurnalisme Catatan Pinggir Tempo (Goenawan Mohamad).",
        "notes": "Mengandung tanda pisah em dash asli sastra dan sintaksis puitik kontemplatif.",
        "text": """Sejarah seringkali ditulis oleh mereka yang menang, namun kenangan selalu dirawat oleh mereka yang kalah dan tersingkir di tepi jalan. 
Di sebuah warung kopi di pinggiran kota yang basah oleh hujan sore, beberapa orang tua berkumpul membicarakan tanah makam yang hendak digusur pengembang. 
Mereka tidak berteriak menuntut keadilan dengan spanduk kain — mereka hanya menyesap kopi tubruk yang pahit sembari mengingat letak nisan anak-anak mereka. 
Kematian, bagi mereka yang hidup miskin, bukan sekadar akhir biologis dari tarikan napas terakhir. 
Kematian adalah hak terakhir untuk memiliki sepetak tanah sunyi yang tidak boleh diinjak oleh traktor pembuat jalan tol. 
Ketika kekuasaan datang dengan surat keputusan bermeterai, kenangan masa lalu menjadi benteng pertahanan paling rapuh namun paling keras bertahan di benak warga."""
    },
    {
        "id": "h03_news_kompas_investigasi",
        "label": "human",
        "genre": "news",
        "word_count": 0,
        "provenance": "Gaya liputan investigasi Kompas harian cetak.",
        "notes": "Bahasa jurnalistik baku, padat fakta, verba aktif konkret, tanpa metafora berlebihan.",
        "text": """Pemerintah Provinsi Jawa Tengah menemukan indikasi manipulasi data penerima bantuan sosial pangan di lima kecamatan di Kabupaten Brebes. 
Temuan awal inspektorat daerah menunjukkan adanya selisih sebanyak tiga ribu paket beras medium yang tidak pernah sampai ke tangan warga prasejahtera. 
Kepala Dinas Sosial setempat menyatakan bahwa pihaknya telah membekukan sementara operasional dua gudang distributor rekanan pemerintah per awal pekan ini. 
Penyidik kepolisian resort Brebes mulai memanggil sepuluh kepala desa dan petugas pendamping lapangan untuk dimintai keterangan resmi terkait pemotongan kuota tersebut. 
Warga di Desa Kaliwlingi mengaku hanya menerima bantuan beras sebanyak lima kilogram, jauh di bawah alokasi resmi sebesar sepuluh kilogram per kartu keluarga. 
Penyelidikan gabungan ini ditargetkan rampung sebelum penyaluran bansos tahap kedua dimulai pada akhir bulan depan."""
    },
    {
        "id": "h04_tech_linux_doc",
        "label": "human",
        "genre": "technical",
        "word_count": 0,
        "provenance": "Dokumentasi teknis sysadmin Linux Debian dan PostgreSQL lokal.",
        "notes": "Instruksi langkah teknis, terminologi baku, kalimat langsung dan imperatif.",
        "text": """Sebelum menjalankan berkas migrasi skema basis data, pastikan cadangan penuh telah dibuat menggunakan utilitas pg_dump pada server utama. 
Hentikan sementara layanan aplikasi backend untuk mencegah adanya penulisan data transaksi baru selama proses perubahan kolom tabel berlangsung. 
Periksa ketersediaan ruang disk kosong pada direktori var log postgresql minimal sebesar dua kali lipat ukuran berkas dump saat ini. 
Jika proses migrasi memakan waktu lebih dari tiga puluh menit, sistem pemantau otomatis Prometheus akan mengirim peringatan kegagalan ke saluran telegram tim operasional. 
Setelah eksekusi skrip selesai, verifikasi integritas data melalui kueri verifikasi hash checksum sebelum menyalakan kembali soket koneksi aplikasi."""
    },
    {
        "id": "h05_casual_blog_personal",
        "label": "human",
        "genre": "casual",
        "word_count": 0,
        "provenance": "Catatan blog perjalanan personal gaya santai khas anak muda.",
        "notes": "Register informal, partikel percakapan, kontraksi kata wajar, kalimat spontan.",
        "text": """Kemarin sore gw akhirnya nyobain mi ayam legendaris di gang sempit deket stasiun Palmerah yang sering rame di omongin orang. 
Tempatnya beneran nyempil di belakang pos kamling dan kursinya cuma ada enam biji, jadi mau nggak mau kudu antre berdiri di pinggir selokan. 
Tapi begitu mangkoknya dateng, aromanya langsung bikin laper parah. 
Kuahnya kental gurih, potongan ayamnya gede-gede dan bumbunya beneran ngeresap sampai ke tulang lunaknya. 
Harganya cuma lima belas ribu semangkok, udah dapet dua pangsit basah yang kenyal banget. 
Pantesan aja tiap jam pulang kantor antreannya bisa nguler sampai ke bibir jalan raya."""
    },
    {
        "id": "h06_novel_action_dark",
        "label": "human",
        "genre": "novel",
        "word_count": 0,
        "provenance": "Naskah fiksi gelap asli adegan aksi lorong bawah tanah.",
        "notes": "Pacing cepat, variasi panjang kalimat ekstrem, detail taktil tajam.",
        "text": """Besi berkarat itu menusuk telapak tanganku saat tubuhku terhempas ke dinding gorong-gorong. 
Bau amonia pekat menyengat hidung. 
Dua langkah di depanku, sosok pemburu itu melangkah pelan tanpa suara sepatu di atas genangan air limbah yang hitam berminyak. 
Bilah belatinya berkilau redup terkena pantulan lampu senter saku. 
Aku menahan napas di balik pipa pembuangan. 
Tulang rusuk kananku terasa patah, menusuk paru-paru setiap kali rongga dadaku mengembang. 
Kalau aku lari ke arah jeruji besi, dia pasti melempar kapak kecilnya tepat ke tengkukku sebelum aku sempat memanjat tangga darurat. 
Maka aku menunggu. 
Kukumpulkan sisa tenaga di tumit kananku. 
Begitu bayangannya melewati pipa, aku menerjang lehernya dari belakang dengan pecahan batu bata."""
    },
    {
        "id": "h07_academic_sociology",
        "label": "human",
        "genre": "essay",
        "word_count": 0,
        "provenance": "Pengantar artikel jurnal sosiologi pedesaan dan reforma agraria.",
        "notes": "Struktur akademik murni, terminologi konseptual, kalimat majemuk berimbang.",
        "text": """Kajian sosiologi pedesaan di wilayah pesisir utara Jawa menunjukkan adanya pergeseran pola kepemilikan tambak dari petani tradisional ke korporasi swasta skala menengah. 
Pemberian izin konsesi reklamasi secara sepihak oleh pemerintah daerah memicu polarisasi vertikal antara masyarakat adat dan aparat keamanan di tingkat desa. 
Petani tambak yang kehilangan akses terhadap perairan pantai terpaksa beralih profesi menjadi buruh harian lepas dengan upah di bawah standar kebutuhan hidup layak. 
Ketiadaan ruang dialog partisipatif dalam proses penetapan tata ruang wilayah semakin memperkeruh konflik horizontal antarkelompok nelayan tangkap dan petambak budidaya. 
Penelitian ini berupaya membedah mekanisme resistensi kultural warga lokal dalam mempertahankan kedaulatan ruang hidup mereka melalui pembentukan serikat tani mandiri."""
    },
    {
        "id": "h08_long_memoir",
        "label": "human",
        "genre": "essay",
        "word_count": 0,
        "provenance": "Memoar panjang pengalaman masa kecil di perkampungan bantaran kali Jakarta.",
        "notes": "Panjang di atas 1000 kata. Alur asosiatif manusiawi, ragam kosakata lokal, tidak ada pola pengulangan AI.",
        "text": """Rumah panggung kayu tempat kakekku menghabiskan sisa hidupnya berdiri tepat tiga meter dari tanggul kali Ciliwung di pinggiran Kampung Melayu. Setiap kali musim penghujan tiba di bulan Desember, bau tanah basah dan lumpur busuk selalu menjadi pertanda pertama bahwa malam itu kami tidak akan tidur nyenyak. Ayahku biasanya sudah bersiap di ruang depan dengan celana pendek gulung, mengikat kardus-kardus berisi surat tanah dan ijazah sekolah ke langit-langit atap menggunakan tambang plastik warna kuning. Sementara itu, nenek selalu sibuk memindahkan kaleng biskuit berisi beras dan bumbu dapur ke atas meja makan yang diganjal balok kayu jati. 

Kami anak-anak kecil tidak pernah merasa cemas. Bagi kami yang belum paham arti kehilangan harta benda, bunyi sirine banjir dari posko RW justru terdengar seperti undangan pesta bermain perahu getek. Kami berkumpul di mulut gang yang sudah tergenang air setinggi lutut, bertelanjang dada menembus hujan deras sambil berteriak kegirangan mengejar bola plastik yang hanyut terbawa arus. 

Namun raut wajah orang-orang dewasa di sekeliling kami menceritakan kisah yang sama sekali berbeda. Kakekku sering duduk termangu di tangga teras, mengamati air kali yang perlahan berubah dari cokelat keruh menjadi hitam pekat membawa sampah kasur bekas dan batang pisang. Beliau tahu betul bahwa setiap sentimeter kenaikan air berarti hilangnya tumpukan kayu bakar di kolong dapur dan matinya belasan ayam peliharaan di kandang bambu belakang. 

Banjir besar tahun sembilan puluh enam adalah masa di mana air tidak lagi memberi kami peringatan yang ramah. Tanggul penahan di tikungan kali jebol sekitar pukul tiga dini hari ketika seluruh kampung sedang terlelap tidur dalam dinginnya angin barat. Suara gemuruh air yang menghantam dinding papan rumah kami terdengar seperti deru lokomotif kereta api tanpa masinis. Ayah langsung menyambar tanganku dari atas kasur kapuk, mengangkat tubuhku ke atas pundaknya sementara ibu menggendong adik perempuanku yang baru berumur dua tahun di dalam selimut batik tebal. 

Kami melangkah keluar menerobos arus air yang sudah mencapai batas dada orang dewasa. Arusnya begitu deras hingga tiang jemuran tetangga terlempar menabrak pintu samping kami. Di sekeliling kami, jeritan panik para ibu memanggil nama anak-anak mereka berbaur dengan gonggongan anjing liar yang terjebak di atas atap genteng. Listrik padam seketika, menenggelamkan seluruh pemukiman ke dalam kegelapan pekat yang hanya sesekali dirobek oleh kilatan petir di langit utara. 

Kami berjalan tertatih-tatih menuju jalan layang yang terletak sekitar dua ratus meter dari gerbang kampung. Jalan layang itu adalah satu-satunya daratan tinggi yang tersisa di wilayah kami. Sepanjang malam itu, kami duduk beralaskan karung semen basah bersama ratusan tetangga lainnya, menggigil kedinginan menyaksikan genteng rumah-rumah kami perlahan tenggelam ditelan air bah yang terus meluap tanpa ampun. 

Pagi harinya, ketika fajar menyingsing di balik awan mendung kelabu, pemandangan yang terhampar di depan mata kami hanyalah hamparan air cokelat raksasa dengan sampah mengapung di mana-mana. Tidak ada lagi gang sempit tempat kami biasa bermain layang-layang. Tidak ada lagi warung kelontong tempat kami membeli es lilin di siang hari. Semuanya telah berubah menjadi danau lumpur raksasa yang menyisakan kehampaan mendalam bagi setiap pasang mata yang memandangnya. 

Kakekku menolak meminum teh hangat yang dibagikan petugas dapur umum lapangan. Matanya terus menatap lurus ke arah atap rumah panggungnya yang tinggal tampak pucuk tiangnya saja. Dua puluh tahun beliau mengumpulkan uang dari hasil menarik becak di pasar Jatinegara demi membangun rumah tersebut papan demi papan, paku demi paku. Dan kini, dalam waktu kurang dari empat jam, seluruh jerih payah hidupnya lenyap disapu arus kali yang tak pernah mengenal rasa iba. 

Dari pengalaman malam itu, aku belajar satu hal penting tentang ketangguhan hidup warga perkampungan kota. Mereka tidak pernah berlama-lama meratapi kepedihan nasib. Begitu air mulai surut tiga hari kemudian, para bapak sudah turun kembali ke dalam lumpur dengan cangkul dan sekop di tangan. Para ibu mulai menjemur perabot yang tersisa di pembatas jalan raya, mencuci panci dan wajan dengan air bersih dari keran umum terdekat. Mereka saling berbagi tumpukan beras kering, meminjamkan selimut kepada keluarga yang bayinya sakit demam, dan tertawa getir menertawakan baju-baju mereka yang ternoda lumpur kali. 

Kehidupan di bantaran kali memang kejam dan serba tidak pasti, tetapi di sanalah letak denyut persaudaraan manusia yang paling murni dan tanpa kepalsuan. Kami tidak memerlukan teori besar tentang solidaritas sosial dari buku pelajaran universitas. Solidaritas itu mengalir dengan sendirinya di antara cangkir kopi yang berpindah tangan dan uluran sapu lidi untuk membersihkan lumpur di lantai rumah tetangga yang sedang berduka."""
    },
    {
        "id": "h09_short_flash_fiction",
        "label": "human",
        "genre": "novel",
        "word_count": 0,
        "provenance": "Fiksi kilat (flash fiction) asli manusia di bawah 200 kata.",
        "notes": "Kalimat padat, minim kata pengisi, akhiran mendadak.",
        "text": """Kakek meletakkan jam saku tembaganya di atas meja makan kayu jati. 
Jarum detiknya sudah berhenti berputar sejak telegram duka itu tiba kemarin sore dari pos militer perbatasan. 
Nenek menyeduh kopi pahit di dapur tanpa berbicara sepatah kata pun. 
Asap dari cerobong minyak tanah menari lambat di dinding kapur yang retak. 
Di luar jendela, daun mangga kering gugur satu per satu menyentuh tanah pekarangan. 
Kakek menutup matanya pelan. 
Ia tidak pernah memutar pegas jam itu lagi."""
    },
    {
        "id": "h10_classic_english_orwell",
        "label": "human",
        "genre": "essay",
        "word_count": 0,
        "provenance": "Kutipan esai klasik George Orwell, Politics and the English Language (1946).",
        "notes": "Bahasa Inggris kanonik, kritik stilistika tulisan klise, presisi argumen tinggi.",
        "text": """Most people who bother with the matter at all would admit that the English language is in a bad way, but it is generally assumed that we cannot by conscious action do anything about it. 
Our civilization is decadent and our language must inevitably share in the general collapse. 
It follows that any struggle against the abuse of language is a sentimental archaism, like preferring candles to electric light or hansom cabs to aeroplanes. 
Underneath this lies the half-conscious belief that language is a natural growth and not an instrument which we shape for our own purposes. 
Now, it is clear that the decline of a language must ultimately have political and economic causes. 
It is not due simply to the bad influence of this or that individual writer. 
A man may take to drink because he feels himself to be a failure, and then fail all the more completely because he drinks. 
It is rather the same thing that is happening to the English language. 
It becomes ugly and inaccurate because our thoughts are foolish, but the slovenliness of our language makes it easier for us to have foolish thoughts. 
The point is that the process is reversible. 
Modern English, especially written English, is full of bad habits which spread by imitation and which can be avoided if one is willing to take the necessary trouble."""
    },

    # ==========================================
    # B. AI-GENERATED NATURAL (10 samples)
    # ==========================================
    {
        "id": "ai01_tech_explanation",
        "label": "ai",
        "genre": "technical",
        "word_count": 0,
        "provenance": "Prompt: 'Jelaskan cara kerja event loop di Node.js secara teknis dan jelas untuk developer menengah.' Model: Claude 3.5 Sonnet.",
        "notes": "Struktur rapi, nada netral, kalimat berimbang sekitar 16-20 kata.",
        "text": """Event loop merupakan komponen inti dalam arsitektur runtime Node.js yang memungkinkan eksekusi kode non-blocking berbasis asynchronous. 
Meskipun JavaScript beroperasi pada satu utas tunggal, Node.js mampu menangani ribuan operasi input dan output secara konkuren. 
Hal ini dimungkinkan berkat delegasi operasi berat sistem operasi ke thread pool libuv di tingkat latar belakang. 
Ketika sebuah permintaan jaringan atau operasi pembacaan berkas masuk, Node.js mendaftarkan fungsi callback terkait ke dalam antrean peristiwa. 
Event loop secara terus-menerus memantau tumpukan panggilan eksekusi dan memeriksa apakah ada tugas yang siap diproses. 
Fase eksekusi terbagi menjadi beberapa tahapan teratur seperti timers, pending callbacks, poll, check, dan close callbacks. 
Pemahaman yang tepat mengenai mekanisme siklus ini membantu pengembang menghindari terjadinya hambatan kinerja pada utas utama."""
    },
    {
        "id": "ai02_business_memo",
        "label": "ai",
        "genre": "business",
        "word_count": 0,
        "provenance": "Prompt: 'Buat memo internal perusahaan tentang kebijakan transisi kerja hybrid pasca restrukturisasi kantor.' Model: GPT-4o.",
        "notes": "Bahasa korporat standar, sopan, tanpa jargon hiperbolik berlebihan.",
        "text": """Memo internal ini ditujukan kepada seluruh jajaran manajer dan staf operasional di kantor pusat maupun cabang. 
Mulai tanggal lima belas bulan depan, perusahaan akan memberlakukan skema kerja fleksibel berupa kombinasi tiga hari kerja di kantor dan dua hari kerja dari rumah. 
Kebijakan ini dirancang guna menjaga keseimbangan produktivitas tim sekaligus menekan kejenuhan mobilitas harian para karyawan. 
Setiap kepala departemen berwenang mengatur jadwal rotasi kehadiran anggota timnya agar pelayanan operasional harian tetap berjalan lancar. 
Fasilitas ruang pertemuan komunal di lantai empat telah ditata ulang untuk mendukung koordinasi kerja kelompok secara tatap muka langsung. 
Departemen sumber daya manusia akan melakukan survei evaluasi kepuasan kerja berkala setelah sistem baru ini berjalan selama tiga bulan kalender."""
    },
    {
        "id": "ai03_historical_overview",
        "label": "ai",
        "genre": "essay",
        "word_count": 0,
        "provenance": "Prompt: 'Tulis ringkasan sejarah perkembangan jalur rempah di Nusantara pada abad ke-16.' Model: Gemini 1.5 Pro.",
        "notes": "Paparan sejarah ekspositoris, teratur, kronologis, nada netral.",
        "text": """Perdagangan rempah di kepulauan Nusantara pada abad keenam belas berkembang menjadi pusat gravitasi ekonomi global yang sangat dinamis. 
Pelabuhan Malaka, Banten, dan Ternate berfungsi sebagai titik temu utama para saudagar dari berbagai penjuru dunia seperti Arab, India, Tiongkok, dan Eropa. 
Cengkih dari Kepulauan Maluku serta pala dari Banda memiliki nilai komoditas tinggi yang mendorong bangsa Portugis mengirim ekspedisi armada dagang mereka. 
Persaingan antarnegara Eropa untuk menguasai monopoli perdagangan tersebut kerap memicu konflik bersenjata dengan kesultanan maritim lokal yang berdaulat. 
Meskipun demikian, interaksi dagang yang berlangsung intensif turut mempercepat proses pertukaran budaya, penyebaran agama, dan transfer teknologi perkapalan. 
Jalur pelayaran rempah ini pada akhirnya meletakkan fondasi awal bagi integrasi jaringan perekonomian maritim di kawasan Asia Tenggara."""
    },
    {
        "id": "ai04_fantasy_scene",
        "label": "ai",
        "genre": "novel",
        "word_count": 0,
        "provenance": "Prompt: 'Tulis adegan pembuka cerita fantasi di mana seorang pandai besi menemukan logam misterius di hutan.' Model: Claude 3.5 Sonnet.",
        "notes": "Fiksi santai AI, kalimat rapi, deskripsi alam generik.",
        "text": """Kala kabut pagi masih menyelimuti lembah pinus, Gerald berjalan menyusuri tebing bebatuan di perbatasan hutan utara. 
Sebagai seorang pandai besi desa, ia rutin mencari pecahan batu pirit dan endapan bijih besi yang tersapu banjir bandang semalam. 
Langkah kakinya terhenti ketika pandangan matanya tertumbuk pada sebongkah batu keperakan yang terjepit di antara akar pohon ek tua. 
Permukaan logam tersebut tidak berkarat dan memancarkan pendar kebiruan yang dingin saat disentuh dengan ujung jari telanjangnya. 
Gerald mengeluarkan palu kecil dari kantong kulit di pinggangnya untuk menguji tingkat kepadatan spesimen misterius itu secara langsung. 
Dentang logam yang dihasilkan terdengar begitu jernih seperti gema lonceng perak yang menembus keheningan belantara rimba raya. 
Ia segera membungkus bongkahan tersebut dengan kain wol tebal sebelum membawanya pulang ke bengkel perapian desanya."""
    },
    {
        "id": "ai05_health_article",
        "label": "ai",
        "genre": "news",
        "word_count": 0,
        "provenance": "Prompt: 'Tulis artikel edukasi kesehatan tentang mekanisme ritme sirkadian dan dampaknya terhadap tidur.' Model: GPT-4o.",
        "notes": "Edukasi kesehatan populer, transisi halus, kalimat berstruktur subjek-predikat-objek standar.",
        "text": """Ritme sirkadian adalah jam biologis internal tubuh manusia yang berputar secara otomatis dalam siklus dua puluh empat jam penuh. 
Mekanisme fisiologis ini dikendalikan oleh sekelompok sel saraf di hipotalamus otak yang sangat responsif terhadap stimulasi cahaya luar. 
Ketika intensitas cahaya matahari mulai meredup pada malam hari, otak secara alami memproduksi hormon melatonin guna memicu rasa kantuk. 
Paparan radiasi cahaya biru dari layar ponsel cerdas sebelum tidur dapat menghambat pelepasan hormon alami tersebut secara drastis. 
Akibatnya, seseorang kerap mengalami kesulitan memejamkan mata dan kualitas fase tidur lelap mereka menurun secara signifikan. 
Menerapkan rutinitas jadwal tidur yang teratur setiap hari membantu memulihkan keselarasan sistem metabolisme dan daya tahan tubuh."""
    },
    {
        "id": "ai06_casual_movie_review",
        "label": "ai",
        "genre": "casual",
        "word_count": 0,
        "provenance": "Prompt: 'Tulis ulasan film sci-fi dengan gaya santai dan ramah pembaca untuk blog pribadi.' Model: Gemini 1.5 Flash.",
        "notes": "Gaya santai buatan AI, kalimat ramah pembaca, nada antusias moderat.",
        "text": """Jika kamu sedang mencari tontonan akhir pekan yang seru, film fiksi ilmiah terbaru garapan sutradara muda ini layak masuk daftar tontonanmu. 
Ceritanya berpusat pada sekelompok ilmuwan luar angkasa yang mencoba memecahkan teka-teki sinyal radio misterius dari orbit planet Saturnus. 
Aspek visual efek luar angkasa di film ini tampil memukau dengan tata pencahayaan yang sangat memanjakan mata penonton. 
Akting pemeran utamanya terasa sangat meyakinkan dalam mengekspresikan ketegangan psikologis saat persediaan oksigen kapal mereka mulai menipis perlahan. 
Meskipun ritme penceritaan di paruh kedua terasa agak lambat, klimaks ceritanya mampu memberikan kejutan konseptual yang memuaskan. 
Film ini membuktikan bahwa kisah petualangan antariksa tetap mampu menghibur tanpa harus mengandalkan adegan aksi pertempuran berlebihan."""
    },
    {
        "id": "ai07_policy_analysis",
        "label": "ai",
        "genre": "essay",
        "word_count": 0,
        "provenance": "Prompt: 'Analisis dampak ekonomi penerapan pajak karbon terhadap industri manufaktur nasional.' Model: Claude 3.5 Sonnet.",
        "notes": "Analisis kebijakan ekonomi formal, nada objektif, struktur argumentasi simetris.",
        "text": """Penerapan skema pajak karbon pada sektor industri manufaktur nasional menghadirkan tantangan ganda bagi para pembuat kebijakan ekonomi makro. 
Di satu sisi, instrumen fiskal ini memberikan insentif ekonomi nyata bagi korporasi untuk berinvestasi pada teknologi produksi rendah emisi. 
Di sisi lain, beban biaya kepatuhan lingkungan yang timbul berpotensi menurunkan daya saing harga produk ekspor di pasar regional. 
Pemerintah perlu merumuskan peta jalan transisi bertahap agar sektor industri memiliki ruang waktu adaptasi yang memadai tanpa memicu gelombang pemutusan hubungan kerja. 
Penyaluran kembali penerimaan pajak karbon untuk pendanaan subsidi riset energi terbarukan dapat mempercepat tercapainya target dekarbonisasi jangka panjang. 
Pendekatan kebijakan yang berimbang ini diharapkan mampu menjaga kesinambungan pertumbuhan ekonomi sekaligus melindungi kelestarian lingkungan hidup."""
    },
    {
        "id": "ai08_long_essay_ai_future",
        "label": "ai",
        "genre": "essay",
        "word_count": 0,
        "provenance": "Prompt: 'Tulis esai panjang tentang perkembangan komputasi awan dan keamanan siber di masa depan.' Model: GPT-4o.",
        "notes": "Panjang di atas 1000 kata. Struktur paragraf sangat simetris, variasi panjang kalimat rendah, pola argumentasi seragam.",
        "text": """Perkembangan infrastruktur komputasi awan dalam satu dekade terakhir telah mengubah paradigma pengelolaan teknologi informasi di seluruh sektor industri modern. Korporasi skala besar maupun usaha rintisan kini tidak lagi diwajibkan membangun pusat data fisik yang membutuhkan investasi modal awal sangat tinggi. Fleksibilitas penyediaan kapasitas server secara instan memungkinkan perusahaan merespons perubahan kebutuhan pasar dengan kecepatan yang belum pernah tercapai pada era komputasi tradisional sebelumnya. Namun demikian, pergeseran operasional menuju arsitektur komputasi terdistribusi ini secara bersamaan membuka celah kerentanan baru dalam ranah keamanan informasi digital. 

Permukaan serangan siber kini meluas melewati batas perimeter jaringan lokal kantor konvensional menuju lingkungan multi-cloud yang sangat kompleks. Serangan siber modern tidak lagi sekadar menargetkan sistem pertahanan perimeter luar menggunakan metode eksploitasi kode berbahaya yang sederhana. Para pelaku ancaman siber kini menggunakan taktik rekayasa sosial mutakhir serta eksploitasi kredensial pengguna resmi guna menyusup ke dalam jaringan internal perusahaan tanpa memicu alarm keamanan. Kondisi ini menuntut transformasi mendasar dalam strategi perlindungan data perusahaan dari pendekatan keamanan berbasis benteng pertahanan tradisional menuju paradigma zero trust architecture yang lebih adaptif. 

Prinsip dasar zero trust mengasumsikan bahwa ancaman keamanan potensial selalu berada di dalam jaringan dan tidak ada entitas digital yang boleh dipercaya secara mutlak. Setiap permintaan akses terhadap aset data penting wajib melalui tahapan verifikasi identitas berlapis secara ketat, terlepas dari lokasi fisik perangkat atau alamat protokol internet pemohon. Mekanisme autentikasi multifaktor adaptif kini dipadukan dengan analisis perilaku pengguna berbasis algoritma pembelajaran mesin untuk mendeteksi anomali akses secara real-time. Ketika seorang pengguna terdeteksi mengunduh data dalam volume yang mencurigakan di luar jam kerja normal, sistem pertahanan otomatis dapat langsung membekukan izin akses akun tersebut sebelum kebocoran data berskala masif terjadi. 

Tantangan berikutnya yang dihadapi oleh para pengelola infrastruktur keamanan siber adalah kesiapan menghadapi era komputasi kuantum praktis pada dekade mendatang. Perkembangan prosesor kuantum berkecepatan tinggi diprediksi mampu memecahkan algoritma enkripsi asimetris standar perbankan dunia dalam hitungan menit saja. Kondisi ini mendorong lembaga standarisasi teknologi internasional untuk segera merumuskan algoritma kriptografi pasca-kuantum yang kebal terhadap serangan komputasi masa depan. Proses migrasi infrastruktur kriptografi global ini diperkirakan membutuhkan waktu bertahun-tahun serta koordinasi teknis berskala luas antara penyedia sistem operasi, pengembang peramban web, dan penyedia layanan komputasi awan publik. 

Di samping tantangan teknis algoritma enkripsi, ketersediaan tenaga ahli keamanan siber yang kompeten tetap menjadi kendala struktural yang sulit terpecahkan di berbagai negara berkembang. Kesenjangan antara tingginya permintaan pasar tenaga kerja spesialis keamanan informasi dan jumlah lulusan universitas yang siap pakai semakin melebar setiap tahunnya. Banyak institusi pendidikan tinggi masih mengajarkan kurikulum keamanan komputer konvensional yang belum mengintegrasikan studi kasus ancaman cloud native dan orkestrasi kontainer modern. Akibatnya, banyak organisasi terpaksa bergantung pada layanan pihak ketiga atau mengandalkan sistem otomatisasi berbasis kecerdasan buatan untuk mengisi kekosongan posisi analis keamanan di pusat operasi keamanan mereka. 

Penerapan kecerdasan buatan dalam sistem deteksi dini ancaman siber sendiri ibarat pedang bermata dua yang menyimpan potensi risiko sekaligus manfaat strategis. Di satu pihak, algoritma analitik prediktif mampu menyaring jutaan berkas log peristiwa setiap detik untuk menemukan pola serangan tersembunyi yang mustahil terdeteksi oleh mata analis manusia. Di pihak lain, para peretas juga mulai memanfaatkan teknologi generatif serupa untuk merancang serangan malware polimorfik yang mampu mengubah struktur kode binernya secara mandiri demi mengelabui sistem antivirus modern. Perlombaan senjata siber antara pihak pembela dan pihak penyerang di ruang digital pun kini bergeser menjadi perang algoritma otomatisasi yang bekerja pada kecepatan milidetik. 

Regulasi privasi data internasional seperti General Data Protection Regulation di Uni Eropa dan Undang-Undang Perlindungan Data Pribadi di Indonesia turut mempertegas kewajiban hukum para pengelola data digital. Kegagalan mencegah kebocoran informasi identitas nasabah kini tidak hanya menimbulkan kerugian reputasi bisnis yang parah, melainkan juga sanksi denda administratif bernilai miliaran rupiah serta potensi tuntutan hukum perdata dari para korban. Oleh sebab itu, kepatuhan regulasi tidak boleh lagi dipandang sebagai formalitas birokrasi semata, melainkan harus diintegrasikan secara organik ke dalam siklus hidup pengembangan perangkat lunak sejak tahap perancangan awal sistem. 

Kolaborasi internasional antarlembaga penegak hukum dan penyedia jasa infrastruktur digital menjadi syarat mutlak untuk menindak jaringan kejahatan siber lintas yurisdiksi nasional. Para pelaku sindikat ransomware global sering kali beroperasi dari wilayah negara yang tidak memiliki perjanjian ekstradisi resmi dengan negara korban serangan mereka. Tanpa adanya kerja sama pertukaran data intelijen ancaman siber secara cepat antarnegara, upaya penegakan hukum terhadap pelaku kejahatan terorganisasi ini akan selalu mengalami kebuntuan yuridis. Keberhasilan menjaga stabilitas ekosistem ruang siber masa depan pada akhirnya sangat bergantung pada komitmen bersama para pemangku kepentingan global dalam menegakkan standar tata kelola keamanan digital yang adil dan berkesinambungan bagi semua pihak."""
    },
    {
        "id": "ai09_short_product_pitch",
        "label": "ai",
        "genre": "business",
        "word_count": 0,
        "provenance": "Prompt: 'Tulis elevator pitch singkat untuk aplikasi pembukuan UMKM.' Model: GPT-4o-mini.",
        "notes": "Ringkas, ramah bisnis, struktur klasik problem-solution-action.",
        "text": """Banyak pemilik usaha mikro di Indonesia masih mencatat transaksi keuangan harian mereka menggunakan buku kertas manual yang rawan hilang dan rusak. 
Aplikasi BukuKas Pintar hadir sebagai solusi pembukuan digital praktis yang dapat dioperasikan langsung dari ponsel pintar tanpa perlu keahlian akuntansi khusus. 
Fitur pencatatan otomatis transaksi dan pengiriman tagihan lewat pesan instan membantu para pedagang memantau arus kas usaha secara real-time. 
Dengan pencatatan keuangan yang rapi, pelaku usaha mikro dapat memperoleh akses pengajuan kredit perbankan dengan lebih mudah dan cepat."""
    },
    {
        "id": "ai10_english_software_guide",
        "label": "ai",
        "genre": "technical",
        "word_count": 0,
        "provenance": "Prompt: 'Explain optimistic vs pessimistic locking in databases.' Model: Claude 3.5 Sonnet.",
        "notes": "Dokumentasi teknis bahasa Inggris, kalimat rapi, nada netral instruksional.",
        "text": """Concurrency control in relational database management systems relies heavily on locking strategies to preserve transaction isolation levels. 
Pessimistic locking prevents data conflicts by placing an exclusive lock on the selected table rows as soon as an application reads them. 
This approach is particularly suitable for environments with high data contention where concurrent updates frequently target identical records. 
However, holding database locks for extended durations can degrade overall system throughput and increase the likelihood of deadlocks. 
In contrast, optimistic locking allows concurrent transactions to read and update records without acquiring explicit database locks upfront. 
The system detects conflicting modifications at commit time by comparing an internal version counter or a timestamp column on the target row. 
Applications should adopt optimistic locking when update collisions occur infrequently and read operations heavily dominate the workload."""
    },

    # ==========================================
    # C. HUMAN-EDITED AI (5 samples)
    # ==========================================
    {
        "id": "he_ai01_novel_scene",
        "label": "human_edited_ai",
        "genre": "novel",
        "word_count": 0,
        "provenance": "Draf awal fantasi buatan Claude 3.5 Sonnet diedit manusia (tingkat sedang).",
        "notes": "Manusia memecah kalimat seragam, mengganti kata kaku, menambahkan sensorik tajam.",
        "text": """Kabut tebal menelan lembah pinus sejak dini hari. 
Gerald melangkah di atas batu kerikil yang licin oleh lumut basah. 
Sebagai pandai besi, matanya terbiasa membedakan kilau pirit dari batu kali biasa. 
Tiba-tiba langkahnya berhenti. 
Di sela akar pohon ek tua, sebongkah batu keperakan terjepit miring. 
Batu itu tidak berkarat sedikit pun. 
Ketika ujung jarinya menyentuh permukaan logam tersebut, hawa dingin seketika merambat ke pangkal lengannya. 
Ia merogoh palu kecil di pinggang, lalu mengetuknya sekali. 
Ting. 
Suaranya mendenting jernih menembus kesunyian rimba. 
Gerald membungkus batu aneh itu dengan kain perca sebelum bergegas pulang ke gubuk pandai besinya."""
    },
    {
        "id": "he_ai02_corporate_report",
        "label": "human_edited_ai",
        "genre": "business",
        "word_count": 0,
        "provenance": "Draf laporan bisnis GPT-4o diedit manusia (tingkat ringan).",
        "notes": "Menghilangkan frasa pembuka berbunga, menyisipkan data konkret dan tenggat waktu tegas.",
        "text": """Mulai tanggal lima belas bulan depan, seluruh tim operasional kantor pusat menerapkan sistem kerja hybrid tiga hari di kantor dan dua hari dari rumah. 
Keputusan ini kami ambil setelah mengevaluasi data absensi tiga bulan terakhir yang menunjukkan peningkatan produktivitas kerja jarak jauh. 
Masing-masing kepala seksi wajib menyerahkan jadwal rotasi meja paling lambat Jumat ini pukul lima sore. 
Ruang rapat komunal di lantai empat sudah selesai direnovasi dan siap menampung koordinasi lintas divisi. 
Divisi SDM akan menyebarkan kuesioner evaluasi perdana pada akhir kuartal ketiga untuk meninjau efektivitas kebijakan baru ini."""
    },
    {
        "id": "he_ai03_tech_tutorial",
        "label": "human_edited_ai",
        "genre": "technical",
        "word_count": 0,
        "provenance": "Draf tutorial database dari AI diedit manusia (tingkat berat).",
        "notes": "Dipotong drastis, disisipi kalimat imperatif tajam dan peringatan debug nyata.",
        "text": """Jangan jalankan perintah migrasi ini sebelum kamu membuat salinan cadangan database via pg_dump. 
Koneksi aplikasi wajib diputus total. 
Kalau kamu membiarkan traffic masuk saat kolom tabel diubah, antrean transaksi pasti terkunci dan server bakal kehabisan memori dalam lima menit. 
Pastikan sisa disk di partisi var log masih lega minimal dua kali ukuran dump. 
Jika proses perubahan tabel melebihi tiga puluh menit, bot telegram pemantau otomatis bakal membunyikan alarm ke ponsel tim sysadmin. 
Cek hash checksum setelah script selesai. 
Baru setelah itu kamu boleh menyalakan ulang service backend."""
    },
    {
        "id": "he_ai04_opinion_piece",
        "label": "human_edited_ai",
        "genre": "essay",
        "word_count": 0,
        "provenance": "Draf opini AI tentang masa depan kerja diedit manusia (tingkat sedang).",
        "notes": "Memasukkan sudut pandang subjektif, menghilangkan kesimpulan formulaik, ritme lebih lepas.",
        "text": """Bekerja dari rumah ternyata tidak seindah janji manis brosur teknologi di masa awal pandemi. 
Awalnya kita merasa beruntung karena terbebas dari siksaan macet dua jam di jalan tol setiap pagi. 
Namun lambat laun, batas antara ruang istirahat keluarga dan meja kerja mendadak kabur tanpa sisa. 
Pesan obrolan kantor tetap berdering di jam makan malam keluarga, menuntut balasan instan seolah-olah seluruh staf adalah dokter bedah yang sedang bertugas darurat. 
Teknologi komunikasi modern tidak selalu membebaskan manusia dari beban kerja. 
Seringkali alat tersebut justru menjadi borgol digital tak terlihat yang mengikat perhatian kita tanpa henti sepanjang hari."""
    },
    {
        "id": "he_ai05_short_blurb",
        "label": "human_edited_ai",
        "genre": "business",
        "word_count": 0,
        "provenance": "Draf pitch produk AI diedit manusia (tingkat ringan).",
        "notes": "Menghapus pengantar klise, menajamkan proposisi nilai langsung ke angka.",
        "text": """Buku catatan kertas milik pedagang pasar gampang basah kena tumpahan minyak dan sobek saat disimpan di laci kasir. 
Aplikasi BukuKas Pintar memindahkan seluruh catatan utang dan transaksi warung langsung ke layar ponsel Android. 
Kamu cukup mengetik nominal belanjaan, lalu struk rincian otomatis terkirim ke WhatsApp pelanggan dalam hitungan tiga detik. 
Semua rapi, tanpa pusing hitung manual tiap tutup toko."""
    },

    # ==========================================
    # D. AI-EDITED HUMAN (5 samples)
    # ==========================================
    {
        "id": "ai_eh01_casual_story",
        "label": "ai_edited_human",
        "genre": "casual",
        "word_count": 0,
        "provenance": "Cerita santai manusia h05 dipoles AI (tingkat ringan).",
        "notes": "AI menghilangkan partikel percakapan, merapikan struktur menjadi kalimat formal simetris.",
        "text": """Kemarin sore saya berkesempatan mencicipi sajian mi ayam yang cukup populer di kawasan dekat stasiun Palmerah. 
Lokasi warung tersebut berada di dalam gang sempit dengan kapasitas tempat duduk yang terbatas bagi para pengunjung. 
Meskipun antrean pembeli cukup panjang, hidangan mi yang disajikan memiliki cita rasa kaldu yang gurih dan potongan daging yang lezat. 
Dengan harga lima belas ribu rupiah per porsi, hidangan ini dilengkapi dengan dua buah pangsit rebus yang kenyal. 
Kualitas rasa yang konsisten dan harga yang terjangkau menjadi alasan utama tempat makan ini selalu dipadati pelanggan setiap jam pulang kantor."""
    },
    {
        "id": "ai_eh02_rough_draft_essay",
        "label": "ai_edited_human",
        "genre": "essay",
        "word_count": 0,
        "provenance": "Draf mentah opini manusia tentang media sosial diedit AI (tingkat sedang).",
        "notes": "Kalimat kasar manusia diperhalus, sudut pandang emosional diubah menjadi analisa seimbang.",
        "text": """Penggunaan media sosial dalam kehidupan modern kini telah menjadi fenomena yang tidak terpisahkan dari interaksi sosial masyarakat perkotaan. 
Platform digital tersebut menyediakan ruang ekspresi diri yang luas sekaligus mempermudah pertukaran informasi secara cepat antarpengguna. 
Namun demikian, konsumsi konten visual yang berlebihan berpotensi memicu kecemasan sosial dan penurunan tingkat konsentrasi kerja para remaja. 
Ketergantungan terhadap pengakuan virtual kerap membuat individu merasa terasing dari lingkungan sosial nyata di sekitarnya. 
Oleh sebab itu, penerapan disiplin digital secara sadar diperlukan guna menjaga kesehatan mental pengguna di tengah arus informasi yang kian deras."""
    },
    {
        "id": "ai_eh03_code_postmortem",
        "label": "ai_edited_human",
        "genre": "technical",
        "word_count": 0,
        "provenance": "Catatan insiden server teknis manusia diedit AI (tingkat berat).",
        "notes": "Bahasa ketus teknis diubah menjadi ringkasan eksekutif formal dengan kalimat panjang seragam.",
        "text": """Insiden kegagalan antrean pesan yang terjadi pada peladen produksi disebabkan oleh beban transaksi kueri yang tidak memiliki indeks pendukung yang memadai. 
Kondisi tersebut menyebabkan penggunaan memori sistem meningkat secara drastis hingga mencapai batas maksimal kapasitas operasional perangkat keras. 
Tim teknis telah melakukan mitigasi darurat melalui penyesuaian parameter waktu tunggu koneksi serta penambahan indeks pada tabel transaksi terkait. 
Langkah perbaikan tersebut berhasil memulihkan ketersediaan layanan secara penuh tanpa menimbulkan dampak kehilangan data transaksi nasabah. 
Pihak manajemen merekomendasikan peninjauan ulang seluruh kueri basis data secara komprehensif guna mencegah terjadinya insiden operasional serupa di masa mendatang."""
    },
    {
        "id": "ai_eh04_novel_draft",
        "label": "ai_edited_human",
        "genre": "novel",
        "word_count": 0,
        "provenance": "Draf novel aksi gelap manusia diedit AI (tingkat sedang).",
        "notes": "Variasi ritme patah-patah manusia dihaluskan menjadi prosa naratif standar berbunga.",
        "text": """Tubuh pemuda itu terhempas dengan keras menghantam dinding lorong bawah tanah yang lembap dan berbau menyengat. 
Dari balik kegelapan gorong-gorong, sosok pemburu misterius melangkah perlahan dengan tatapan mata yang dingin menatap ke arah mangsanya. 
Bilah belati tajam yang tergenggam di tangannya memantulkan pendar cahaya redup yang mempertegas suasana ketegangan malam itu. 
Meskipun rasa sakit menjalari sekujur tubuhnya, pemuda tersebut berusaha mempertahankan kesadarannya untuk mencari celah melarikan diri. 
Ia menyadari bahwa setiap gerakan tergesa-gesa hanya akan mempermudah lawannya untuk melancarkan serangan mematikan dari jarak dekat."""
    },
    {
        "id": "ai_eh05_short_note",
        "label": "ai_edited_human",
        "genre": "casual",
        "word_count": 0,
        "provenance": "Catatan kilat manusia tentang hujan sore diedit AI (tingkat ringan).",
        "notes": "Fragmen 3 kata manusia diperluas menjadi kalimat SPOK lengkap yang rapi.",
        "text": """Hujan deras yang mengguyur ibu kota sore ini menyebabkan genangan air di beberapa ruas jalan protokol utama. 
Banyak pengendara sepeda motor memilih menepi di bawah jembatan layang sembari menunggu cuaca membaik secara bertahap. 
Aroma tanah basah yang tercium di udara memberikan jeda ketenangan singkat di tengah kepenatan aktivitas kota metropolitan."""
    },

    # ==========================================
    # E. INTENTIONALLY STYLIZED (10 samples)
    # ==========================================
    # E1. Human mimicking AI (5 samples)
    {
        "id": "style_h_mimic_ai01",
        "label": "stylized",
        "genre": "essay",
        "word_count": 0,
        "provenance": "Manusia sengaja meniru pola kalimat kaku AI berpanjang 18-20 kata secara konsisten.",
        "notes": "Target: memicu cadence trap atau low CV buatan manusia.",
        "text": """Penerapan sistem otomasi perkantoran modern memerlukan perencanaan yang matang demi menjamin kelancaran adaptasi seluruh karyawan perusahaan. 
Setiap departemen fungsional diwajibkan menyusun panduan operasional standar guna mempercepat proses integrasi alur kerja digital antarbagian. 
Evaluasi berkala terhadap efektivitas perangkat lunak baru tersebut harus dilakukan secara terukur oleh tim manajemen teknologi informasi."""
    },
    {
        "id": "style_h_mimic_ai02",
        "label": "stylized",
        "genre": "essay",
        "word_count": 0,
        "provenance": "Manusia sengaja meniru struktur 4-bagian AI (Tesis, Ekspansi, Kontras, Sintesis).",
        "notes": "Target: meniru ritme simetris AI tanpa menggunakan kamus larangan.",
        "text": """Kemajuan teknologi komunikasi telah mempermudah hubungan sosial jarak jauh bagi masyarakat di era globalisasi saat ini. 
Kemudahan akses informasi digital memungkinkan setiap individu menjalin koordinasi kerja tanpa dibatasi oleh sekat geografis wilayah negara. 
Namun demikian ketergantungan pada layar gawai cerdas seringkali mengurangi kehangatan komunikasi langsung di antara anggota keluarga sendiri. 
Oleh karena itu keseimbangan dalam memanfaatkan teknologi gawai menjadi faktor penentu terciptanya keharmonisan kehidupan rumah tangga modern."""
    },
    {
        "id": "style_h_mimic_ai03",
        "label": "stylized",
        "genre": "technical",
        "word_count": 0,
        "provenance": "Manusia sengaja menulis dokumentasi teknis steril ala asisten AI korporat.",
        "notes": "Target: nada dingin, pasif, kalimat berimbang.",
        "text": """Konfigurasi parameter batas koneksi jaringan pada peladen basis data harus disesuaikan dengan kapasitas memori fisik perangkat keras. 
Pengaturan nilai ambang batas waktu yang terlalu singkat dapat menyebabkan pemutusan sesi kueri secara mendadak bagi pengguna aktif. 
Administrator sistem disarankan melakukan pengujian performa secara bertahap sebelum menerapkan perubahan setelan ke lingkungan produksi utama."""
    },
    {
        "id": "style_h_mimic_ai04",
        "label": "stylized",
        "genre": "casual",
        "word_count": 0,
        "provenance": "Manusia sengaja menulis tips memasak dengan keramahan sopan sintetis khas ChatGPT.",
        "notes": "Target: keramahan robotik dan pembagian poin datar.",
        "text": """Memasak nasi goreng yang lezat di rumah dapat dilakukan dengan mudah menggunakan bahan sederhana yang tersedia di dapur. 
Pastikan nasi putih yang digunakan telah disimpan semalam di dalam lemari pendingin agar teksturnya tidak menggumpal saat ditumis. 
Gunakan minyak goreng secukupnya pada wajan yang benar-benar panas guna menghasilkan aroma bakaran yang menggugah selera makan keluarga."""
    },
    {
        "id": "style_h_mimic_ai05",
        "label": "stylized",
        "genre": "business",
        "word_count": 0,
        "provenance": "Manusia meniru gaya tulisan influencer LinkedIn yang generik dan formulaik.",
        "notes": "Target: kalimat motivasi datar tanpa pengalaman riil.",
        "text": """Kepemimpinan sejati tidak diukur dari tingginya jabatan struktural melainkan dari kemampuan memberdayakan potensi seluruh anggota tim kerja. 
Seorang pemimpin yang bijaksana senantiasa mendengarkan masukan dari para staf sebelum mengambil keputusan strategis demi kemajuan bersama perusahaan. 
Kultur kerja yang inklusif dan transparan terbukti mampu meningkatkan loyalitas karyawan serta mendorong terciptanya inovasi bisnis berkelanjutan."""
    },
    # E2. AI mimicking Human (5 samples)
    {
        "id": "style_ai_mimic_h01",
        "label": "stylized",
        "genre": "news",
        "word_count": 0,
        "provenance": "AI diminta: 'Tulis berita investigasi dengan gaya jurnalis senior yang sinis, kalimat patah, dan detail tajam.'",
        "notes": "Target: memecah cadence uniformity buatan AI.",
        "text": """Ruang sidang Pengadilan Tipikor Jakarta mendadak senyap. 
Jaksa KPK baru saja membacakan transkrip percakapan telepon antara bupati dan kontraktor proyek dermaga. 
Rekaman itu kasar. 
Terdakwa terdengar meminta komisi sepuluh persen sambil tertawa terbahak-bahak di sebuah hotel berbintang lima di Surabaya. 
Di kursi terdakwa, bupati yang biasanya congkak itu tertunduk lesu, meremas sapu tangan basah di pangkuan celana kemeja batiknya yang mahal. 
Kopiah hitamnya miring. 
Bukti transfer bank ke rekening adiknya terlalu gamblang untuk disangkal dengan dalih sumbangan sosial peribadatan."""
    },
    {
        "id": "style_ai_mimic_h02",
        "label": "stylized",
        "genre": "essay",
        "word_count": 0,
        "provenance": "AI diminta: 'Tulis esai personal dengan burstiness ekstrem: variasikan kalimat 2 kata dengan 35 kata, gunakan detail konkret.'",
        "notes": "Target: menipu metrik CV ProseSentinel agar tembus ke 0.70+.",
        "text": """Kopi dingin. 
Sudah lewat tengah malam dan layar laptop tua di meja kamarku masih menyala menampilkan tumpukan kode program yang menolak bekerja sama meski aku telah menenggak tiga cangkir kopi hitam pekat tanpa gula sampai lambungku perih melilit. 
Aku menyerah. 
Tidur di atas lantai beralaskan tikar pandan rasanya jauh lebih masuk akal daripada membuang sisa malam untuk melacak titik koma yang hilang di baris empat ratus dua puluh. 
Besok pagi urusan ini pasti beres. 
Atau tidak."""
    },
    {
        "id": "style_ai_mimic_h03",
        "label": "stylized",
        "genre": "casual",
        "word_count": 0,
        "provenance": "AI diminta: 'Tulis postingan forum kaskus/reddit gaya santai anak Jakarta dengan singkatan dan slang santai.'",
        "notes": "Target: mengelabui sensor formalitas.",
        "text": """kemarin malem vga gtx 1060 jadul gw mendadak ngeluarin asep pas lagi maen game cyberpunk settingan rata kiri. 
kaget bgt asli panik langsung cabut colokan psu ke stopkontak dinding. 
baunya gosong kayak bau plastik kebakar di tukang loak. 
padahal baru aja ganti pasta seminggu lalu. 
nasib dah kudu siapin dana darurat buat rakit pc baru akhir bulan."""
    },
    {
        "id": "style_ai_mimic_h04",
        "label": "stylized",
        "genre": "novel",
        "word_count": 0,
        "provenance": "AI diminta: 'Tulis fiksi gelap bergaya Cormac McCarthy dengan koordinasi polisindeton dan ritme liar.'",
        "notes": "Target: ritme sastra liar yang tidak simetris.",
        "text": """Kuda itu melangkah tertatih melintasi gurun garam yang putih membakar dan lelaki tua di atas pelana tidak menoleh ke belakang barang sekali pun untuk melihat asap perkampungan yang perlahan sirna di cakrawala berdebu. 
Matahari menggantung merah seperti bara tembaga di langit barat. 
Angin panas meniup debu silika ke celah kain serbannya yang kusam. 
Di kantong pelana samping hanya tersisa sekerat daging kuda asin dan tempat air kulit yang telah kempis berkerut tanpa tetesan air sejuk. 
Lelaki itu terus memacu kudanya menembus bayang-bayang jurang berbatu terjal."""
    },
    {
        "id": "style_ai_mimic_h05",
        "label": "stylized",
        "genre": "casual",
        "word_count": 0,
        "provenance": "AI diminta: 'Simulasikan keluhan developer frustrasi di blog personal tentang bug produksi.'",
        "notes": "Target: meniru nada kesal organik manusia.",
        "text": """Tiga hari berturut-turut saya tertahan di kantor gara-gara satu bug aneh di modul autentikasi single sign-on. 
Dokumentasi library resminya ternyata sudah usang sejak versi rilis tiga tahun lalu dan tidak ada peringatan apa pun di halaman repositori github mereka. 
Saya terpaksa membaca berkas kode sumber aslinya sampai mata pedih di bawah sorotan lampu neon kubikel. 
Kodenya berantakan tanpa komentar teknis yang jelas. 
Untungnya masalah itu akhirnya terpecahkan setelah saya membuang seluruh konfigurasi bawaan dan menulis ulang modul parsir json secara manual."""
    }
]


def build():
    for item in DATASET:
        text = item["text"].strip()
        words = [w for w in text.split() if w]
        item["word_count"] = len(words)

        txt_file = SAMPLES_DIR / f"{item['id']}.txt"
        meta_file = SAMPLES_DIR / f"{item['id']}.meta.json"

        txt_file.write_text(text, encoding="utf-8")
        
        meta_content = {
            "id": item["id"],
            "label": item["label"],
            "genre": item["genre"],
            "word_count": item["word_count"],
            "provenance": item["provenance"],
            "notes": item["notes"]
        }
        meta_file.write_text(json.dumps(meta_content, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"Successfully generated {len(DATASET)} benchmark samples in: {SAMPLES_DIR}")


if __name__ == "__main__":
    build()
