# Sumber data kabupaten/kota Maluku + Papua

Dataset: `kabkota-maluku-papua.json` — 63 kabupaten/kota, 8 provinsi.
Diakses 25 Desember 2026. Hanya riset + file data; Space/`index.html` tidak diubah.

## Pemetaan kode (penting)

- `province_code` = **kode proyek**: 81 Maluku, 82 Maluku Utara, **91 Papua Barat,
  92 Papua**, 93 Papua Selatan, 94 Papua Tengah, 95 Papua Pegunungan,
  96 Papua Barat Daya.
- `code` = **kode Kemendagri resmi** kabupaten/kota: **91 Papua, 92 Papua Barat**,
  93 Papua Selatan, 94 Papua Tengah, 95 Papua Pegunungan, 96 Papua Barat Daya
  (Kepmendagri No. 300.2.2-2138 Tahun 2025, dimutakhirkan Kepmendagri
  No. 300.2.2-2430 Tahun 2025).
- Akibatnya awalan `code` Papua Barat (`92.xx`) dan Papua (`91.xx`) **tidak sama**
  dengan `province_code` proyeknya. Cocokkan provinsi lewat `province_name`.
  Provinsi pemekaran 2022 memakai kode baru penuh: Papua Selatan `93.01–93.04`,
  Papua Tengah `94.01–94.08`, Papua Pegunungan `95.01–95.08`,
  Papua Barat Daya `96.01–96.05` + `96.71` Kota Sorong (bukan lagi kode lama
  `92.01/92.04/92.05/92.09/92.10/92.71` dari masa masih di Papua Barat).

## Basis angka

- **population**: BPS, proyeksi/estimasi **pertengahan 2025** (jiwa), tabel
  kabupaten/kota pada publikasi provinsi *Provinsi … Dalam Angka 2026*
  (Badan Pusat Statistik, 27 Februari 2026) untuk tiap provinsi. Lengkap
  63/63, tidak ada null dan tidak perlu turun ke tahun lain.
  Maluku Utara, Papua, Papua Selatan, Papua Tengah, dan Papua Pegunungan
  menerbitkan nilai per kabupaten/kota terbulatkan ke puluhan jiwa; nilai
  dipertahankan apa adanya.
- **area_km2**: BPS, luas daratan (km²) dari tabel yang sama
  (*Dalam Angka 2026*). Ini **bukan** luas Kepmendagri 300.2.2-2138/2025
  berbasis Badan Informasi Geospasial (BIG) yang dipakai daftar
  kabupaten/kota Wikipedia bahasa Indonesia; kedua basis berbeda, mis.
  Merauke 45.013,35 (BPS) vs 45.016,452 (Kemendagri/BIG), Maluku Tengah
  8.253,92 vs 8.253,421, total Provinsi Papua 81.383,30 (BPS) vs ±82.680,96
  (basis lain). Jangan mencampur kedua basis dalam satu perbandingan.
- **capital**: ibu kota/pusat pemerintahan; kota memakai nama kotanya sendiri
  kecuali Tidore Kepulauan (Soasio). Varian resmi vs de facto ada di field
  `note` JSON (Deiyai Tigi/Waghete, Yahukimo Sumohai/Dekai,
  Maybrat Kumurkek per PP No. 41 Tahun 2019).
- Angka BPS di atas dibaca dari transkripsi tabel provinsi tersebut
  (halaman provinsi Wikipedia bahasa Inggris yang mengutip publikasi BPS
  *Dalam Angka 2026* per provinsi), lalu dicek jumlahnya terhadap total
  provinsi BPS yang sama (lihat Verifikasi). Halaman tabel BPS sendiri
  tidak merender isi lewat pengambilan teks.

## Sumber per provinsi

- **81 Maluku (11 = 9 kab + 2 kota)** — BPS *Provinsi Maluku Dalam Angka 2026*;
  transkripsi: https://en.wikipedia.org/wiki/Maluku_province
- **82 Maluku Utara (10 = 8 + 2)** — BPS *Provinsi Maluku Utara Dalam Angka 2026*
  (Katalog-BPS 1102001.82); transkripsi: https://en.wikipedia.org/wiki/North_Maluku
- **91 proyek Papua Barat (7 kab)** — BPS *Provinsi Papua Barat Dalam Angka 2026*;
  transkripsi: https://en.wikipedia.org/wiki/Papua_Barat
- **92 proyek Papua (9 = 8 + 1)** — BPS *Provinsi Papua Dalam Angka 2026*;
  transkripsi: https://en.wikipedia.org/wiki/Papua_(Indonesian_province)
- **93 Papua Selatan (4 kab)** — BPS *Provinsi Papua Selatan Dalam Angka 2026*;
  transkripsi: https://en.wikipedia.org/wiki/South_Papua
- **94 Papua Tengah (8 kab)** — BPS *Provinsi Papua Tengah Dalam Angka 2026*;
  transkripsi: https://en.wikipedia.org/wiki/Central_Papua
- **95 Papua Pegunungan (8 kab)** — BPS *Provinsi Papua Pegunungan Dalam Angka 2026*;
  transkripsi: https://en.wikipedia.org/wiki/Highland_Papua
- **96 Papua Barat Daya (6 = 5 + 1)** — BPS *Provinsi Papua Barat Daya Dalam Angka 2026*;
  transkripsi: https://en.wikipedia.org/wiki/Southwest_Papua
  (tabelnya masih menulis kode lama 92.xx; kode diganti ke 96.xx resmi di atas)
- Kode/nama/jumlah kabupaten-kota: Kepmendagri No. 300.2.2-2138 Tahun 2025
  (salinan resmi: https://peraturan.bpk.go.id/Download/384752/Kepmen%20300.2.2-2138%20Tahun%202025.pdf)
  dan pemutakhiran 300.2.2-2430 Tahun 2025; daftar kode Papua Barat Daya
  96.01–96.05/96.71 terkonfirmasi pada transkripsi Kepmendagri 2025.
- Ibu kota Maybrat: PP No. 41 Tahun 2019 (Kumurkek, Distrik Aifat) —
  https://peraturan.go.id/id/pp-no-41-tahun-2019
- Ibu kota Deiyai: portal resmi Kabupaten Deiyai (Ibu Kota: Tigi; bupati
  berkantor di Waghete, Distrik Tigi) — https://new.deiyaikab.go.id/profil/lambang-daerah

## Verifikasi

JSON ter-parse; 63 baris; 63 `code` unik; tidak ada field kosong/null.

| province_code (proyek) | Provinsi | Kab | Kota | Total | Σ population | Σ area_km2 |
|---|---|---|---|---|---|---|
| 81 | Maluku | 9 | 2 | 11 | 1.970.563 | 46.158,21 |
| 82 | Maluku Utara | 8 | 2 | 10 | 1.373.830 | 31.465,98 |
| 91 | Papua Barat | 7 | 0 | 7 | 587.645 | 60.275,33 |
| 92 | Papua | 8 | 1 | 9 | 1.073.650 | 81.383,40 |
| 93 | Papua Selatan | 4 | 0 | 4 | 549.650 | 117.849,16 |
| 94 | Papua Tengah | 8 | 0 | 8 | 1.492.280 | 61.079,59 |
| 95 | Papua Pegunungan | 8 | 0 | 8 | 1.484.870 | 52.508,67 |
| 96 | Papua Barat Daya | 5 | 1 | 6 | 636.434 | 39.122,95 |
| **Total** | | **57** | **6** | **63** | | |

Σ population sama persis dengan total provinsi BPS untuk Maluku, Papua Barat,
Papua Selatan, Papua Pegunungan, Papua Barat Daya; selisih ±10 jiwa untuk
Maluku Utara (+10), Papua (+10), Papua Tengah (−10) karena pembulatan puluhan
di tabel BPS. Σ area sama persis untuk Maluku Utara, Papua Barat, Papua
Selatan, Papua Tengah, Papua Barat Daya; selisih kecil Maluku (−0,06 dari
46.158,27), Papua (+0,10 dari 81.383,30), Papua Pegunungan (+0,01 dari
52.508,66; total tabel transkripsi tertulis 52.505,66, diduga salah ketik 3,00).

## Keraguan / catatan

1. **Halmahera Tengah (82.02)**: seri provinsi BPS memberi 63.100 jiwa,
   sedangkan publikasi BPS tingkat kabupaten untuk pertengahan 2025 menyebut
   115.083 jiwa — selisih sangat besar (kawasan industri nikel Weda).
   Dataset memakai seri provinsi agar konsisten dan menjumlah ke total
   provinsi; jangan pakai 63.100 untuk klaim lokal tanpa peringatan.
2. **Pegunungan Bintang (95.02)**: seri provinsi BPS 84.710 jiwa vs estimasi
   kabupaten sendiri pertengahan 2024 sebesar 114.581 jiwa. Dataset memakai
   seri provinsi, dengan peringatan yang sama.
3. Publikasi BPS tingkat kabupaten/kota juga berbeda dari seri provinsi di
   tempat lain (mis. Maluku Tengah 435.735 vs 445.618; Deiyai 93.168 vs
   108.360 pada estimasi kabupaten), dan luas kabupaten versi BPS kabupaten
   bisa jauh berbeda. Dataset ini satu basis saja: seri provinsi BPS.
4. Angka Dukcapil/Kemendagri (penduduk terdaftar, mis. per Desember 2024 pada
   Kepmendagri 2025) berbeda sistematis dari proyeksi BPS pertengahan 2025
   dan tidak dipakai di sini.
5. Ibu kota dengan varian: Tidore Kepulauan Soasio/Soasiu (de facto),
   Deiyai Tigi (resmi) vs Waghete (kantor bupati), Yahukimo Sumohai (resmi)
   vs Dekai (de facto), Maybrat Kumurkek (PP 41/2019) vs Aifat/Ayamaru pada
   tabel lama, Manokwari Selatan Ransiki (juga ditulis Boundij-Ransiki),
   Dogiyai Kigamani (juga dieja Kigimani), Mamberamo Tengah Kobakma
   (kadang Kobagma).
6. Nama resmi: Kepulauan Tanimbar (dulu Maluku Tenggara Barat),
   Kepulauan Yapen, Pulau Morotai, Pulau Taliabu, Tidore Kepulauan —
   `name` tanpa awalan Kabupaten/Kota sesuai permintaan; Kabupaten Jayapura
   dan Kota Jayapura serta Kabupaten Sorong dan Kota Sorong dibedakan oleh
   `type` + `code`.
