# Sumber data kabupaten/kota Kalimantan + Sulawesi

Dataset: `kabkota-kalimantan-sulawesi.json` — 137 kabupaten/kota, 11 provinsi.
Diakses 25 Desember 2026. Hanya riset + file data; Space/`index.html` tidak diubah.

## Kode

- `province_code` = kode proyek, sama dengan kode provinsi Kemendagri kawasan ini:
  61 Kalimantan Barat, 62 Kalimantan Tengah, 63 Kalimantan Selatan,
  64 Kalimantan Timur, 65 Kalimantan Utara, 71 Sulawesi Utara,
  72 Sulawesi Tengah, 73 Sulawesi Selatan, 74 Sulawesi Tenggara,
  75 Gorontalo, 76 Sulawesi Barat.
- `code` = kode Kemendagri kabupaten/kota menurut Keputusan Menteri Dalam Negeri
  Nomor 300.2.2-2138 Tahun 2025 (25 April 2025) jo. Nomor 300.2.2-2430 Tahun 2025
  (23 Juni 2025; perubahan 2430 hanya menyangkut lampiran pulau Aceh dan
  Sumatera Utara, jadi kode/luas Kalimantan+Sulawesi tetap mengikuti 2138).
  Batang tubuh resmi: https://peraturan.bpk.go.id/Download/384752/Kepmen%20300.2.2-2138%20Tahun%202025.pdf
  Lampiran tabel kode tidak ikut terambil dari PDF BPK, jadi kode diverifikasi
  lewat transkripsi Kepmendagri 2025 `cahyadsn/wilayah` sebagaimana disajikan
  apiindonesia.id (sinkron 18 September 2026), mis.
  https://apiindonesia.id/wilayah/sulawesi-selatan/ ,
  https://apiindonesia.id/wilayah/sulawesi-tenggara/ ,
  https://apiindonesia.id/wilayah/sulawesi-utara/ ,
  https://apiindonesia.id/wilayah/sulawesi-barat/ .
- Kabupaten berkode `.01` dst., kota `.71` dst. Celah nomor adalah sisa sejarah
  pemekaran/pindah provinsi dan tidak diisi: mis. Kalimantan Timur tidak punya
  64.04–64.06/64.10 (bekas wilayah Kalimantan Utara), Sulawesi Selatan tidak
  punya 73.19–73.21/73.23/73.25 (bekas wilayah Sulawesi Barat).
- **Kode BPS dapat berbeda dari kode Kemendagri** — jangan menukar keduanya.
  Contoh: urutan/kode BPS Kalimantan Utara dan Sulawesi Barat berbeda dari
  Kemendagri (Kemendagri Kaltara: Bulungan 65.01, Malinau 65.02, Nunukan 65.03,
  Tana Tidung 65.04, Tarakan 65.71; Sulbar: Pasangkayu 76.01, Mamuju 76.02,
  Mamasa 76.03, Polewali Mandar 76.04, Majene 76.05, Mamuju Tengah 76.06),
  dan Mahakam Ulu berkode Kemendagri **64.11** (angka 64.12 yang beredar di
  beberapa daftar berbahasa Inggris bukan kode Kemendagri).

## Basis angka

- **population**: BPS, proyeksi penduduk pertengahan tahun (Juni) **2025** hasil
  Sensus Penduduk 2020, Tabel 3.1.1 publikasi *Provinsi … Dalam Angka 2026*
  untuk seluruh 11 provinsi. Lengkap 137/137, tidak ada `null`, tidak perlu
  turun ke tahun lain. Presisi terbitan berbeda: Kalimantan Barat dan Sulawesi
  Barat jiwa eksak; sembilan provinsi lain ribu jiwa 2 desimal sehingga nilai
  kelipatan 10 jiwa (dikali 1.000 apa adanya, digit tidak dikarang).
- Ini **bukan** data administrasi Dukcapil/Kemendagri dan bukan SUPAS 2025.
  Angka "2025" pada daftar kabupaten/kota Wikipedia bahasa Indonesia yang
  mengutip Kepmendagri adalah Dukcapil (Semester II Desember 2024), mis. Berau
  299.005 dan Pontianak 687.031 — jangan dicampur dengan seri proyeksi BPS ini
  (Berau 265.300; Pontianak 686.019). Kolom populasi transkripsi Kepmendagri
  juga Dukcapil, tidak dipakai.
- **area_km2**: luas daratan Tabel 1.1.1 publikasi yang sama ("Luas Daerah dan
  Jumlah Pulau Menurut Kabupaten/Kota, 2025"), basis Kepmendagri
  300.2.2-2138/2025 jo. 300.2.2-2430/2025 dengan penghitungan terkait Badan
  Informasi Geospasial (BIG). Presisi: Kalbar, Kalteng, Kalsel, Kaltim, Sulteng
  3 desimal; Sulut, Sulsel, Sultra, Gorontalo, Sulbar 2 desimal; Kaltara km²
  bulat apa adanya (BPS Kaltara hanya menghitung luas daratan; luas laut
  647.494 ha tidak termasuk).
- Dataset provinsi proyek `statistik-v17.json` memakai luas basis Kepmendagri
  100.1.1-6117/2022, jadi total luas provinsi dari dataset ini sedikit berbeda
  (basis 2025 lebih baru). Itu perbedaan basis, bukan kesalahan.
- **capital**: ibu kota/pusat pemerintahan menurut kolom ibu kota Tabel 1.1.1
  BPS; untuk kota nama kota itu sendiri. Varian dicatat di field `note` JSON:
  Sanggau–Kapuas dan Ketapang–Delta Pawan (BPS Kalbar menulis Sanggau/Ketapang),
  Paser–Tana Paser (lama: Tanah Grogot), Mahakam Ulu–Long Bagun (lama: Ujoh
  Bilang), Kabupaten Gorontalo–Limboto (BPS menulis Gorontalo). Majene–Banggae
  dan Mamuju–Mamuju mengikuti BPS Sulbar.
- Ejaan nama mengikuti BPS: Baubau (Kemendagri: "Bau Bau"), Tolitoli
  (Kemendagri: "Toli-Toli"), Palangka Raya (Kemendagri: "Palangkaraya"),
  Kepulauan Siau Tagulandang Biaro (Kemendagri menyingkat "Kep. …"),
  Pangkajene dan Kepulauan, Parepare.
- Ada dua baris bernama "Gorontalo" (kabupaten 75.01 dan kota 75.71); kunci
  unik adalah `code`, bukan nama.

## Caveat IKN (Kalimantan Timur)

Penajam Paser Utara (400.030) dan Kutai Kartanegara (845.620) menunjukkan
lonjakan proyeksi sangat besar terkait Ibu Kota Nusantara; BPS mencatat laju
2020–2025 Penajam Paser Utara 18,49%/tahun dan proyeksi 2026 sebesar 523.290.
Ini proyeksi BPS, bukan pencacahan/registrasi, dan sangat sensitif terhadap
asumsi perpindahan IKN. IKN bukan kabupaten/kota tersendiri dalam dataset;
wilayahnya berada di Penajam Paser Utara dan Kutai Kartanegara. Ibu kota
provinsi tetap Samarinda.

## Sumber per provinsi

Semua: BPS *Provinsi … Dalam Angka 2026*, Tabel 1.1.1 (luas/ibu kota) dan
Tabel 3.1.1 (populasi), kecuali catatan Kalimantan Selatan.

- **61 Kalimantan Barat (14 = 12 kab + 2 kota)** — Katalog-BPS 1102001.61.
  Populasi jiwa eksak, luas 3 desimal.
- **62 Kalimantan Tengah (14 = 13 + 1)** — Katalog-BPS 1102001.62,
  No. publikasi 62000.26011, rilis 27 Februari 2026.
  https://kalteng.bps.go.id/id/publication/2026/02/27/bfa5f180218f9a391faa1db7/provinsi-kalimantan-tengah-dalam-angka-2026.html
- **63 Kalimantan Selatan (13 = 11 + 2)** — Katalog-BPS 1102001.63,
  No. publikasi 63000.26002, rilis 27 Februari 2026.
  https://kalsel.bps.go.id/id/publication/2026/02/27/959d9fd419f6605686913df8/provinsi-kalimantan-selatan-dalam-angka-2026.html
  **Catatan kejujuran sumber:** PDF/tabel BPS Kalsel tidak terindeks/terbuka
  saat riset, jadi populasi diambil dari transkripsi sekunder (tabel provinsi
  Wikipedia bahasa Inggris) yang mengutip BPS *Dalam Angka 2026*, dan luas
  3 desimal dari daftar turunan Kepmendagri 2138/2025 yang pembulatannya cocok
  dengan tabel BPS 2 desimal. Jumlah komponen cocok dengan total provinsi BPS
  (selisih +10 jiwa pembulatan), tetapi baris per baris belum diverifikasi
  langsung ke PDF BPS.
- **64 Kalimantan Timur (10 = 7 + 3)** — Katalog-BPS 1102001.64,
  No. publikasi 64000.26002, rilis 27 Februari 2026.
  https://kaltim.bps.go.id/id/publication/2026/02/27/04aee2d8df20c43097e76658/provinsi-kalimantan-timur-dalam-angka-2026.html
- **65 Kalimantan Utara (5 = 4 + 1)** — Katalog-BPS 1102001.65,
  No. publikasi 65000.26005. Luas km² bulat apa adanya.
- **71 Sulawesi Utara (15 = 11 + 4)** — Katalog-BPS 1102001.71,
  No. publikasi 71000.26004, rilis 27 Februari 2026.
  https://sulut.bps.go.id/id/publication/2026/02/27/84057ab69f4a926b10cc4c70/provinsi-sulawesi-utara-dalam-angka-2026.html
- **72 Sulawesi Tengah (13 = 12 + 1)** — Katalog-BPS 1102001.72,
  No. publikasi 72000.26005.
- **73 Sulawesi Selatan (24 = 21 + 3)** — Katalog-BPS 1102001.73,
  No. publikasi 73000.26003, rilis 27 Februari 2026.
  https://sulsel.bps.go.id/en/publication/2026/02/27/fa1adde42bea0a82c4e86dcb/provinsi-sulawesi-selatan-dalam-angka-2026.html
- **74 Sulawesi Tenggara (17 = 15 + 2)** — Katalog-BPS 1102001.74,
  No. publikasi 74000.26004, rilis 27 Februari 2026.
  https://sultra.bps.go.id/id/publication/2026/02/27/0a2f575443da4bc73c5fd629/provinsi-sulawesi-tenggara-dalam-angka-2026.html
- **75 Gorontalo (6 = 5 + 1)** — Katalog-BPS 1102001.75,
  No. publikasi 75000.26003.
- **76 Sulawesi Barat (6 = 6 + 0)** — Katalog-BPS 1102001.76,
  No. publikasi 76000.26004. Populasi jiwa eksak.

## Verifikasi

JSON ter-parse; 137 baris; 137 `code` unik; awalan `code` cocok dengan
`province_code`; tipe hanya `kabupaten`/`kota` dan konsisten dengan rentang
kode (kota ≥ .71); tidak ada field wajib kosong/`null`.
Jumlah komponen vs total provinsi terbitan BPS (selisih = pembulatan presisi
cetak, bukan kesalahan ekstraksi):

| Kode | Provinsi | Kab | Kota | Total | Σ populasi | Total BPS | Selisih | Σ luas (km²) | Total luas pembanding |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 61 | Kalimantan Barat | 12 | 2 | 14 | 5.766.030 | 5.766.030 | 0 | 147.018,063 | 147.018,063 |
| 62 | Kalimantan Tengah | 13 | 1 | 14 | 2.845.010 | 2.844.990 | +20 | 153.430,363 | 153.430,363 |
| 63 | Kalimantan Selatan | 11 | 2 | 13 | 4.323.340 | 4.323.330 | +10 | 37.125,426 | 37.125,43 (2 des.) |
| 64 | Kalimantan Timur | 7 | 3 | 10 | 4.267.600 | 4.267.600 | 0 | 126.951,758 | 126.951,758 |
| 65 | Kalimantan Utara | 4 | 1 | 5 | 749.360 | 749.370 | −10 | 69.901 | 69.901 (bulat) |
| 71 | Sulawesi Utara | 11 | 4 | 15 | 2.721.440 | 2.721.440 | 0 | 14.488,42 | 14.488,43 |
| 72 | Sulawesi Tengah | 12 | 1 | 13 | 3.156.100 | 3.156.100 | 0 | 61.496,983 | 61.496,983 |
| 73 | Sulawesi Selatan | 21 | 3 | 24 | 9.563.130 | 9.563.130 | 0 | 45.323,98 | 45.323,98 |
| 74 | Sulawesi Tenggara | 15 | 2 | 17 | 2.836.760 | 2.836.740 | +20 | 36.139,29 | 36.139,30 |
| 75 | Gorontalo | 5 | 1 | 6 | 1.242.250 | 1.242.240 | +10 | 12.024,99 | 12.024,98 |
| 76 | Sulawesi Barat | 6 | 0 | 6 | 1.525.335 | 1.525.335 | 0 | 16.590,67 | 16.590,67 |

## Keraguan yang tersisa

1. Kalimantan Selatan belum diverifikasi baris-per-baris ke PDF BPS resmi
   (transkripsi sekunder yang mengutip BPS Dalam Angka 2026; total cocok).
2. Kode Kemendagri diverifikasi lewat transkripsi `cahyadsn/wilayah`, bukan
   lampiran resmi Kepmendagri (lampiran tidak ikut terambil dari PDF BPK).
3. Ibu kota/ejaan varian seperti pada field `note` (Kapuas/Delta Pawan,
   Tana Paser/Tanah Grogot, Long Bagun/Ujoh Bilang, Limboto, Baubau/Bau Bau,
   Tolitoli/Toli-Toli, Palangka Raya/Palangkaraya).
4. Proyeksi Penajam Paser Utara/Kutai Kartanegara sangat bergantung asumsi IKN.
