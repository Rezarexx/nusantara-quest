# Audit Sumber Resmi Nusantara Quest

Diaudit 25 Desember 2026 atas permintaan rez. Data yang diaudit: `konten-v12.json`
(bahasa daerah, alam khas, pahlawan/tokoh, sejarah singkat) dan `budaya-v21.json`
(pakaian adat, senjata tradisional, festival, sapaan) untuk 38 provinsi — total
304 sel field. Data penduduk/ekonomi/sosial tidak diaudit ulang karena sudah BPS resmi.

**Batas data:** rumah adat, tari, dan kuliner dasar tidak punya file data di workspace
(hanya ada di Space), jadi tiga field itu **belum diaudit** dalam laporan ini.

## Metode

Verifikasi hanya dari sumber resmi/semi-resmi: Kemendikbud/Kemendikdasmen (Warisan
Budaya Takbenda, Peta Bahasa, Badan/Balai Bahasa), Kemensos/Setkab/Setneg (gelar
pahlawan nasional), pemerintah provinsi/kab/kota `.go.id`, BRIN, BIG, BPS, KSDAE/
Kehutanan (taman nasional), dan Indonesia.travel (Kemenpar, semi-resmi). Sebagian bukti
berupa snippet hasil pencarian dari domain resmi; halaman kunci dibuka dan dicek isinya.
Wikipedia/blog/media tidak dipakai sebagai bukti. Status:

- **V** — terverifikasi resmi (ada URL resmi yang mendukung klaim lama).
- **K** — perlu koreksi menurut sumber resmi (nilai lama vs koreksi di bawah).
- **B** — belum ketemu sumber resmi. B **bukan** berarti klaimnya salah; berarti belum
  boleh ditampilkan sebagai fakta terverifikasi resmi.

Catatan klasifikasi bahasa: koreksi bahasa kebanyakan soal status menurut Peta Bahasa
Kemendikdasmen (dialek vs bahasa tersendiri, atau tidak tercatat di provinsi itu).
Itu standar resmi yang dipakai audit ini; klasifikasi linguistik lain bisa berbeda.

## Ringkasan cakupan per field (dari 38 provinsi)

| Field | V terverifikasi resmi | K perlu koreksi | B belum ketemu resmi |
|---|---:|---:|---:|
| Bahasa daerah | 15 | 23 | 0 |
| Alam khas | 37 | 1 | 0 |
| Pahlawan/tokoh | 36 | 0 | 2 |
| Sejarah singkat | 34 | 3 | 1 |
| Pakaian adat | 28 | 6 | 4 |
| Senjata tradisional | 32 | 0 | 6 |
| Festival | 33 | 3 | 2 |
| Sapaan daerah | 19 | 3 | 16 |
| **Total (304 sel)** | **234 (77%)** | **39 (13%)** | **31 (10%)** |

Per kawasan: Sumatra 66 V / 10 K / 4 B; Jawa–Bali–Nusa Tenggara 60/8/4;
Kalimantan–Sulawesi 66/14/8; Maluku–Papua 42/7/15.

Kesimpulan jujur: alam khas, tokoh, sejarah, senjata, dan festival sebagian besar
sudah terverifikasi resmi. Yang paling lemah adalah **sapaan** (16 dari 38 belum
ketemu sumber resmi) dan **klasifikasi bahasa** (23 dari 38 perlu penyesuaian
nama/status menurut Peta Bahasa). Tidak ada tokoh tanpa gelar yang salah dilabeli
pahlawan nasional.

## Koreksi wajib

### Kode provinsi Papua (data, bukan isi)
Ada dua sistem kode resmi berbeda. Kemendagri: 91 Papua, 92 Papua Barat, 93 Papua
Selatan, 94 Papua Tengah, 95 Papua Pegunungan, 96 Papua Barat Daya — cocok dengan
`konten-v12.json`, jadi `budaya-v21.json` tertukar di 91/92. Kode statistik BPS
(SIRUSA) berbeda lagi (91 Papua Barat, 92 Papua Barat Daya, 94 Papua, 95 Papua
Selatan, 96 Papua Tengah, 97 Papua Pegunungan) dan kedua file tidak cocok dengannya.
Tetapkan satu sistem secara eksplisit (disarankan Kemendagri), samakan kedua file,
dan jangan menyebut kode Kemendagri sebagai kode BPS.
Bukti: https://posyandu.kemendagri.go.id/lms/helpdesk/tracking/ ·
https://sirusa.web.bps.go.id/metadata/variabel/151567

### Bahasa — sesuaikan dengan Peta Bahasa Kemendikdasmen
Rujukan utama: https://petabahasa.kemendikdasmen.go.id/ (halaman pulau/provinsi).

- **Aceh:** Alas = dialek bahasa Batak; "Melayu Tamiang" tidak tercatat — yang
  tercatat Minangkabau dialek Tamiang di Aceh Tamiang.
- **Sumatera Barat:** hapus Melayu (tercatat: Batak Mandailing, Mentawai, Minangkabau).
- **Sumatera Selatan:** "Besemah" → Basemah tercatat di Lampung, bukan Sumsel;
  Ogan tidak tercatat untuk Sumsel.
- **Bengkulu:** Serawai dan "Melayu Bengkulu" = dialek bahasa Bengkulu.
- **Lampung:** Komering = dialek bahasa Lampung di provinsi itu.
- **Bangka Belitung:** hapus Hakka (Peta hanya Melayu + Kayu Agung); Melayu
  Bangka/Belitung satu bahasa.
- **Kepulauan Riau:** hapus Batak dan Minangkabau dari daftar tercatat.
- **DKI Jakarta:** hapus Jawa → Betawi/Melayu Betawi, Sunda.
- **Jawa Barat:** hapus Betawi → Sunda, Jawa dialek Cirebon.
- **DI Yogyakarta:** hapus Sunda dan Melayu → Jawa dialek Solo-Yogya saja.
- **Jawa Timur:** Osing = dialek bahasa Jawa, bukan bahasa terpisah.
- **Banten:** hapus Betawi → Sunda, Jawa dialek Pantura/Serang.
- **NTT:** Uab Meto → nama Peta Bahasa Dawan/Timor; "Melayu Kupang" belum
  terverifikasi sebagai nama entri resmi.
- **Kalimantan Barat:** Iban dan Kanayatn/Kendayan = dialek bahasa Melayu menurut
  Peta Bahasa.
- **Kalimantan Selatan:** Dayak Meratus/Bukit satu bahasa dengan Banjar.
- **Kalimantan Timur:** tidak ada bahasa "Kutai" tersendiri (Melayu wilayah Kutai)
  dan Banjar tidak tercatat di daftar Peta Bahasa Kaltim.
- **Sulawesi Utara:** Tombulu dialek Minahasa; Mongondow dialek Bolaang Mongondow;
  Sangir tercatat sebagai Sangihe Talaud.
- **Sulawesi Tengah:** Mori = nama dialek-dialek Pamona.
- **Sulawesi Selatan:** Tae' = dialek bahasa Toraja.
- **Gorontalo:** Suwawa dan Atinggola = dialek bahasa Gorontalo.
- **Sulawesi Barat:** Kalumpang = dialek bahasa Mamasa.
- **Maluku Utara:** Tidore = dialek bahasa Ternate menurut Peta Bahasa (dokumen
  Pemkot Tidore menyebutnya bahasa — klasifikasi resmi berbeda; catat keduanya).
- **Papua Pegunungan:** "Nduga" belum terdokumentasi sebagai nama bahasa; ganti
  dengan bahasa terdokumentasi di wilayah itu (mis. Kenyam Niknene) atau labeli
  sebagai suku/wilayah.

### Alam, sejarah, pakaian, festival, sapaan
- **Alam Jawa Tengah:** kepudang kuduk-hitam → **kepodang emas** (fauna identitas
  resmi). https://esdm.jatengprov.go.id/berita/read/427/dirgahayu-provinsi-jawa-tengah
- **Sejarah NTT:** UU 64/1958 membentuk Bali, NTB, **dan** NTT dari eks Sunda
  Kecil/NIT — bukan NTT saja langsung dari Provinsi Sunda Kecil.
- **Sejarah Kalimantan Timur:** "Kutai Martapura" → **Kutai Martadipura** (BRIN).
  https://ejournal.brin.go.id/nw/article/download/5695/4150
- **Sejarah Papua Tengah:** hapus "Saireri" — wilayah adat Saereri adalah Biak
  Numfor, Supiori, Kepulauan Yapen, Waropen (Provinsi Papua sekarang). Papua Tengah
  berkaitan dengan Mee Pago, dibentuk UU 15/2022 pada 25 Juli 2022. Peringatan:
  halaman Pemprov Papua Tengah sendiri menyalin redaksi keliru ini — jangan jadikan
  acuan. Bukti wilayah adat: Perpres 105/2021 lampiran (peraturan.bpk.go.id).
- **Pakaian Bengkulu:** baju betabur atribusi pengantin Kabupaten Mukomuko, bukan
  generik "pengantin Melayu Bengkulu".
- **Pakaian Kalimantan Barat:** "Telok Belanga" → **Teluk Belanga**; bukti King
  Baba/King Bibinge lemah (bukan dari Kalbar/WBTb), perlu sumber Kalbar.
- **Pakaian Gorontalo:** "Makuta" → **Mukuta** (Pemprov Gorontalo); nama Paluwala
  belum terverifikasi.
  https://berita.gorontaloprov.go.id/2018/08/15/peserta-upacara-hut-proklamasi-bakal-gunakan-pakaian-adat/
- **Pakaian Maluku:** kebaya dansa adalah pakaian **lelaki** menurut Pemkot Ambon,
  bukan perempuan. https://ambon.go.id/pakaian-adat/
- **Pakaian Maluku Utara:** kimun gia = pakaian permaisuri, persempit dari
  "perempuan bangsawan Ternate/Tidore".
- **Pakaian Papua Barat:** hapus detail ewer/mogra yang tak terverifikasi resmi;
  pakai contoh Arfak versi BRIN. https://gana-prototype.brin.go.id/exploreAsset-90
- **Festival Danau Toba:** jangan klaim selalu tahunan (pernah dievaluasi dua
  tahunan oleh Pemprov Sumut/BPODT).
- **Festival Tabuik Pariaman:** puncak tidak selalu tepat 10 Muharram, bisa bergeser
  10–15 Muharram menyesuaikan akhir pekan.
- **Festival Teluk Ambon:** bulan September–Oktober tidak stabil (bukti resmi
  Agustus 2019 dan September 2017); longgarkan jadwal.
- **Sapaan bukan sapaan harian:** Kaltara "Benuanta" = motto provinsi; Sulawesi
  Utara "Torang Samua Basudara" = semboyan; Sulawesi Tenggara "Inae konasara iye
  pinesara" = falsafah adat Tolaki. Labeli sebagai semboyan/falsafah atau kosongkan;
  pengganti sapaan harian resmi ketiganya belum ketemu — jangan mengarang.
- **Ejaan/nama kecil:** babirusa (bukan "babi rusa"); Sayyang Pattu'du; Gawe Dayak
  Naik Dango; Festival Wisata Budaya Pasar Terapung; tokoh Kaltara lebih tepat
  "Wira Amir bergelar Amiril Mukminin"; ejaan resmi Meyah/Meyakh dan Sough (Sougb);
  Maya tanpa apostrof (bukan Ma'ya).

### Tokoh — tidak ada koreksi gelar
Semua tokoh yang dilabeli pahlawan nasional memang bergelar resmi, termasuk Sultan
Muhammad Salahuddin (NTB) yang baru dianugerahi 10 November 2025 (Keppres
116/TK/2025). Tokoh tanpa gelar — Sultan Syarif Abdurrahman (Kalbar), Amiril
Mukminin (Kaltara; Pemprov eksplisit: Kaltara belum punya pahlawan nasional), Idrus
bin Salim Al-Jufri (Sulteng; eksplisit bukan pahlawan nasional), Sultan Murhum
(Sultra), John Gluba Gebze, Thom Beanal, Wim Motok Mabel, Balthasar Kambuaya —
sudah benar tidak diberi gelar itu; pertahankan. Bukti gelar terlemah: Sultan Mahmud
Badaruddin II (katalog perpustakaan Pemprov Sumsel; Kemensos/Keppres langsung tidak
ketemu — nomor Keppres jangan dikarang).

## Belum terverifikasi resmi (B) — tandai, jangan tampilkan sebagai fakta pasti

- **Sapaan (16):** Riau "Apa khabar?", Jambi "Apo kabar?", Bengkulu "Apo kabar?",
  Kepri "Apa khabar?", DKI "Ape kabar?", Madura frasa lengkap "Bârâmma kabhârrâ?"
  (hanya *bârâmma* = bagaimana yang terverifikasi Balai Bahasa Jatim), Melayu Kupang
  "Lu pung kabar dong karmana?", Banjar "Kaya apa habar?", Kaili "Tabe" (terdukung
  sebagai Bugis–Makassar/Mandar, atribusi Kaili belum), Gorontalo "Paladu u
  dumodupo" (hanya *dumodupo* = pagi), Mandar "Salama'" (*tabe'* Mandar kandidat
  pengganti terdokumentasi), Biak arti persis "Syowi/kasumasa", Hatam "Acem
  njabiyotio", Asmat "dormomo", Mee "koyao", Moi "Lau Wobok".
- **Senjata (6):** Sundu (NTT; daftar resmi menyebut pedang surik), sabel/peda
  Minahasa (Sulut), wamilo (Gorontalo), badik Mandar spesifik (Sulbar), uka/mapega
  Mee (Papua Tengah), dan senjata spesifik Moi/Papua Barat Daya.
- **Pakaian (4):** nama Karai–Wuyang/Laku Tepu/Salu–Baniang (Sulut), koteka/moge
  Mee detail dan tauri Kamoro (Papua Tengah), holim/sali/yokal Dani dari sumber
  yang diizinkan (Papua Pegunungan; noken terverifikasi Kemenbud), istilah
  angsling/agmai/woser Moi (Papua Barat Daya). Beberapa V pakaian juga hanya
  sebagian nama terverifikasi (ewah, Ta'a/Sapei Sapaq, selampoy, Pattuqduq Towaine).
- **Festival (2):** Festival Teluk Doreh/Doreri Manokwari (nama dan tahun mulai
  hanya dari media), Festival Danau Paniai MeeMoWoAu (tidak ada halaman
  pemkab/pemprov/Kemenpar yang mengonfirmasi).
- **Tokoh (2):** klaim spesifik John Gluba Gebze sebagai tokoh Marind-Anim/
  penggagas pemekaran, dan Thom Beanal/LEMASA — tokohnya tidak mengklaim gelar
  pahlawan nasional (aman), tetapi klaim spesifiknya belum ada sumber resmi.
- **Sejarah (1):** unsur "pesisir Onin berhubungan dengan Tidore" (Papua Barat);
  pendaratan Mansinam 1855 terverifikasi Pemprov.

## Batas kejujuran audit

1. B berarti belum ketemu sumber resmi dalam pencarian ini, bukan terbukti salah —
   terutama sapaan daerah dan budaya Papua, yang dokumentasi resminya memang tipis.
   Sapaan Hatam, Moi, Asmat, dan Mee pada dasarnya butuh konfirmasi penutur/Balai
   Bahasa, bukan pencarian web.
2. Peta Bahasa masih memakai label provinsi lama untuk Papua, jadi pemetaan bahasa
   ke provinsi sekarang memakai lokasi kabupaten/kota pada entri.
3. Sebagian bukti V berupa snippet domain resmi, bukan pembacaan halaman penuh;
   Indonesia.travel dihitung semi-resmi (Kemenpar). Beberapa `.go.id` resmi di luar
   daftar awal (Kemenkeu, Kemenag, KSDAE, BPK, Setkab/Setneg, ANRI) ikut terpakai
   dan dinyatakan apa adanya.
4. Satu provinsi umumnya multietnis: pakaian/sapaan/festival adalah contoh suku/
   bahasa terdokumentasi, bukan seragam provinsi. Budaya lintas provinsi (Melayu,
   Minangkabau, Batak, Dayak, Banjar, Bugis–Makassar, Mandar, Tabot/Tabuik,
   parang-salawaku, koteka/noken) tidak diklaim eksklusif.
5. Rumah adat, tari, dan kuliner dasar belum diaudit (tidak ada file datanya di
   workspace). Audit ini tidak mengubah file JSON mana pun; koreksi di atas menunggu
   keputusan integrasi.
