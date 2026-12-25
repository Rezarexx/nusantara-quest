# Nusantara Quest — Audit & Rencana Lanjutan

Tanggal audit: 24 Desember 2026
Sumber: `nusantara_quest__1__0_tnzu.zip` (29 KB), diekstrak ke folder ini. ZIP asli tidak diubah.

## Isi proyek saat ini

Hanya 2 file:

- `index.html` — 120 KB, 2.506 baris, satu file utuh (HTML + CSS + JavaScript).
- `README.txt` — cara membuka dan ringkasan fitur.

Judul: **Nusantara Quest — Ensiklopedia Interaktif 2D Retro Indonesia**.

## Fitur yang sudah ada

- Peta interaktif 38 provinsi (zoom, pan, klik provinsi, tooltip, pencarian, filter kepulauan, mode warna pulau/zona waktu/kab-kota/desa).
- Data 38 provinsi lengkap: kode wilayah, ibu kota, kepulauan, zona waktu, jumlah kabupaten/kota/kecamatan/desa, rumah adat, tari, kuliner, ikon destinasi, dan ringkasan. Total terhitung: 416 kabupaten, 98 kota, 7.285 kecamatan, 83.762 desa/kelurahan.
- Panel detail provinsi 3 tab: Ringkasan, Budaya, Statistik (dengan peringkat dan perbandingan rata-rata nasional).
- Kodeks 38 provinsi: kartu, pencarian, filter pulau & zona waktu, 5 pilihan urutan.
- Halaman statistik: 3 grafik Chart.js (top 10 desa terbanyak, distribusi zona waktu, komposisi kab/kota per kepulauan).
- Tas marka buku (bookmark) tersimpan di localStorage.
- Gamifikasi ringan: +100 XP per provinsi baru, level 1–10, 5 pangkat penjelajah, 6 misi "temukan provinsi" (+250 XP), progres tersimpan di localStorage.
- 4 tema visual: RPG Perkamen, Cyberpunk Arcade, Game Boy Klasik, Cozy Pastel.
- Efek suara 8-bit (WebAudio), filter layar CRT, jam WIB/WITA/WIT, tombol provinsi acak, tampilan mobile dengan menu hamburger.

## Hasil pemeriksaan

- Sintaks JavaScript: lolos `node --check`.
- Data: 38 provinsi, 38 kode unik, 6 target misi semuanya valid.
- Sumber peta TopoJSON (jsDelivr/GitHub) terjangkau saat dicek 24 Des 2026.
- Belum diuji visual di browser/HP rez; pemeriksaan ini statis + cek sumber peta.

## Kelemahan / batas saat ini

1. **Wajib internet.** Tailwind, D3, TopoJSON client, Chart.js, Lucide, Google Fonts, dan data peta semuanya dimuat dari CDN. Offline = tampilan dan peta rusak.
2. **Game-nya masih tipis.** Baru 6 misi klik provinsi; tidak ada kuis, tantangan, pencapaian, misi harian, atau layar tamat. XP habis setelah 38 provinsi + 6 misi.
3. **Tidak ada reset progres** (hanya hapus bookmark), tidak ada ekspor/impor simpanan.
4. **Tombol SFX & CRT tersembunyi di HP** (hanya tampil ≥640px).
5. **Sumber data belum transparan di UI**: hanya tulisan "DATA: KEMENDAGRI & TOPOJSON 38 PROVINSI (CC BY 4.0)" tanpa tahun data/tautan; komentar kode menyebut apiindonesia.id, Indonesiabaik.id, Wikipedia.
6. Belum ada ikon aplikasi, manifest PWA, atau bungkus APK Android.

## Pilihan arah lanjutan

### A. Jadikan game beneran (rekomendasi)
Tambah mode kuis (tebak provinsi dari peta/ibu kota/ikon/budaya), misi bertingkat per kepulauan (7 bab), pencapaian, dan layar tamat + sertifikat penjelajah. Fondasi data 38 provinsi sudah lengkap, jadi ini nilai tambah terbesar tanpa mengubah identitas proyek.

### B. Bungkus jadi APK Android offline
Semua CDN dan data peta dibundel lokal, lalu dibungkus WebView jadi APK kecil yang jalan tanpa internet di HP rez. Cocok kalau targetnya dipakai/dibagikan sebagai aplikasi.

### C. Rapikan versi web dulu
Perbaiki tombol SFX/CRT di HP, tambah reset progres, tampilkan sumber & tahun data, uji tampilan mobile, lalu siapkan untuk di-hosting.

## Urutan yang disarankan

A dulu (game terasa hidup) → C seperlunya selama pengerjaan → B terakhir setelah konten final, supaya APK tidak perlu dibungkus ulang berkali-kali.

Setiap tahap berhenti untuk review rez sebelum lanjut, sesuai pola kerja proyek rez lainnya.

## Keputusan rez & status v1.1 (24 Des 2026)

Rez memilih: **ensiklopedia interaktif versi website** (bukan game kuis, bukan APK).
Sarkim mengerjakan tahap v1.1 website di `index.html` (asli v1.0 disimpan di `backup/`):

- Halaman baru **JELAJAH**: Provinsi Hari Ini, 14 Fakta Nusantara, Bandingkan Dua Provinsi,
  Penjelajah Budaya (rumah adat/tari/kuliner/ikon 38 provinsi).
- Tautan langsung `?prov=KODE` & `?view=...`, tombol salin tautan di panel provinsi.
- Riwayat terakhir dilihat + reset progres di halaman TAS.
- Tombol SFX/CRT kini ada di menu HP; pencarian mencakup budaya/kuliner/ringkasan; pintasan "/".
- Meta website (deskripsi, Open Graph, favicon), footer sumber data, label v1.1.
- Paket: `out/nusantara-quest-website-v1.1.zip` (index.html + README.txt), siap unggah ke hosting statis.

QA: sintaks JS lolos, tidak ada ID ganda, semua target getElementById ada, 38 provinsi utuh.
Belum diuji visual di browser/HP rez — menunggu review rez. Masih wajib internet (CDN + data peta).

Langkah berikutnya (pilihan rez): buat Space agar bisa dibuka langsung dari Muse,
tambah konten ensiklopedia (sejarah, bahasa daerah, flora/fauna, pahlawan), atau siapkan hosting sendiri.

### Space selesai (24 Des 2026)
Space `nusantara-quest` jadi dan bisa dibuka langsung dari Muse. Adaptasi Space: aset lokal
(tidak bergantung CDN), mesin peta JavaScript biasa pengganti d3, dialog reset dalam halaman,
tombol salin menyalin kartu info provinsi + kode ?prov=. Audit builder: nol error konsol,
peta termuat desktop + HP 390px, menu mobile lengkap, Jelajah/banding/budaya/panel/Tas/Data
terprobe. Belum terprobe langsung: klik provinsi di peta, zoom, ganti tema, pencarian.
Progres/marka memakai localStorage browser, tidak dijamin awet antarperangkat.
Menunggu review rez di HP.

### Konten v1.2 (24 Des 2026)
Rez memilih lanjut tambah konten. Riset 4 kawasan menghasilkan data/konten-v12.json
(38 provinsi: bahasa daerah, alam khas, pahlawan/tokoh, sejarah singkat) + data/konten-v12-sumber.md.
Terintegrasi ke index.html v1.2: tab Budaya panel provinsi (+4 kartu), Penjelajah Budaya
(8 kategori), tabel perbandingan (+4 baris), pencarian, Provinsi Hari Ini, footer sumber.
Paket out/nusantara-quest-website-v1.2.zip. QA: 38x4 field tergabung, sintaks JS lolos,
tidak ada ID ganda. Catatan kejujuran: sebagian field hanya terverifikasi lewat
Wikipedia/profil provinsi; tokoh tanpa gelar pahlawan nasional tidak diklaim bergelar;
klasifikasi bahasa tertentu diperdebatkan (detail di file sumber). Space diperbarui menyusul.

## Arahan visual berto — jelajah kabupaten/kota (2026-12-25)
Daftar baris kartu krem bingkai hitam, ikon pin ibu kota, lencana kecil Kab./Kota, nama besar, penduduk+luas kecil rata kanan. Kotak cari + tombol urut retro (nama/penduduk/luas, penanda arah). Detail seperti kartu provinsi mini: siluet provinsi berpin lokasi, angka penduduk+luas besar berikon, tahun sumber kecil. HP satu kolom, target sentuh besar, nama panjang tidak terpotong.

## Arahan visual berto — pin kab/kota di peta (2026-12-25)
Pin kecil lingkaran bingkai hitam titik warna kawasan; ibu kota provinsi pin lebih besar berbintang kecil. Label bertahap: zoom jauh ibu kota provinsi, zoom dekat nama kab/kota, alas krem tipis. Kawasan padat: geser label bukan pin (koordinat jujur). Pin terpilih membesar cincin kuning berdenyut, kartu detail mini seperti detail kab/kota.

## Arahan visual berto — budaya mendalam v3.5 (2026-12-25)
Kartu lagu ikon not piksel tanpa lirik penuh; alat musik ilustrasi piksel alas museum; wisata ikon lanskap piksel kecil tanpa meniru foto berhak cipta; upacara publik bendera/panggung tanpa kostum sakral. Seukuran kartu budaya, palet 4 tema, belum terverifikasi resmi lencana kecil abu-abu.

## Arahan visual berto — akun/profil/leaderboard v3.6 (2026-12-25)
Kartu kuis/tantangan terkunci bergembok piksel besar tombol Buat Akun/Masuk; profil kartu krem avatar inisial nama + gelar/level/XP/cap/lencana; leaderboard baris krem medali emas-perak-perunggu 3 teratas, baris akun sendiri sorot kuning. Palet 4 tema, satu kolom HP.

## Arahan visual berto — avatar cowok/cewek v3.7 (2026-12-25)
Dua kartu pilihan berdampingan karakter piksel setengah badan besar label Cowok/Cewek, terpilih cincin kuning + centang. Penjelajah masa kini beransel pakaian polos, tanpa kostum adat sakral/tokoh berhak cipta. Pratinjau besar di profil sebelum simpan, avatar lingkaran kecil leaderboard kepala sama, palet 4 tema.

## Arahan visual berto — tab Quest v3.8 (2026-12-25)
Tab Quest ikon gulungan misi, aktif mengikuti tema. Empat kartu krem berurutan Misi/Kuis/Tantangan/Leaderboard ikon piksel besar judul besar kemajuan kecil. Kuis/tantangan bergembok sebelum masuk. Jelajah tanpa kartu quest. HP satu kolom, palet 4 tema.
