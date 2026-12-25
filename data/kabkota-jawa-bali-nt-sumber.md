# Sumber data kabupaten/kota Jawa + Bali + Nusa Tenggara

Dataset: `kabkota-jawa-bali-nt.json` — 160 kabupaten/kota, 9 provinsi
(31 DKI Jakarta 6, 32 Jawa Barat 27, 33 Jawa Tengah 35, 34 DI Yogyakarta 5,
35 Jawa Timur 38, 36 Banten 8, 51 Bali 9, 52 NTB 10, 53 NTT 22).
Diakses 2026-12-25. Seluruh field terisi; tidak ada `null`.

## Sumber per field

- **code, name, type**: kode Kemendagri kabupaten/kota (kabupaten `.01` dst.,
  kota `.71` dst.); awalan kode sama dengan `province_code` proyek untuk
  kawasan ini. Nama resmi tanpa awalan Kabupaten/Kota. DKI Jakarta terdiri
  atas 1 kabupaten administrasi (Kepulauan Seribu, 31.01) dan 5 kota
  administrasi (31.71–31.75), ditandai field `administrative_status`;
  `type` tetap `kabupaten`/`kota`.
- **capital, area_km2**: Tabel 1.1.1 "Luas Daerah dan Jumlah Pulau Menurut
  Kabupaten/Kota" pada publikasi BPS provinsi di bawah (kolom ibu kota dan
  luas km²).
- **population**: Tabel 3.1.1 publikasi yang sama, kolom 2025 =
  **proyeksi penduduk pertengahan tahun (Juni) 2025 hasil Sensus Penduduk
  2020** (seri Proyeksi Penduduk Indonesia 2020–2050; DKI Jakarta dan
  DI Yogyakarta menyebut seri 2020–2035; Bali menyebut Proyeksi Penduduk
  LF SP2020 — basis SP2020 yang sama). Bukan data Dukcapil, bukan SUPAS 2025,
  dan kolom 2026 tidak dipakai.

## Publikasi per provinsi

Semua "Provinsi … Dalam Angka 2026" rilis 27 Februari 2026, kecuali Jawa
Timur (lihat catatan).

| Kode | Publikasi (BPS provinsi) | Katalog | No. Publikasi | Halaman publikasi |
|---|---|---|---|---|
| 31 | Provinsi DKI Jakarta Dalam Angka 2026 (Vol. 56) | 1102001.31 | 31000.26005 | https://jakarta.bps.go.id/id/publication/2026/02/27/6fbb5e306389718511827127/provinsi-dki-jakarta-dalam-angka-2026.html |
| 32 | Provinsi Jawa Barat Dalam Angka 2026 (Vol. 51) | 1102001.32 | 32000.260003 | https://jabar.bps.go.id/id/publication/2026/02/27/2f027354da10870634aa1648/provinsi-jawa-barat-dalam-angka-2026.html |
| 33 | Provinsi Jawa Tengah Dalam Angka 2026 (Vol. 51, revisi 6 Okt 2026) | 1102001.33 | 33000.26008 | https://jateng.bps.go.id/id/publication/2026/02/27/c15d76de2a762acd2303c346/provinsi-jawa-tengah-dalam-angka-2026.html |
| 34 | Provinsi Daerah Istimewa Yogyakarta Dalam Angka 2026 (Vol. 48, revisi 21 Mei 2026) | 1102001.34 | 34000.26002 | https://yogyakarta.bps.go.id/id/publication/2026/02/27/77355be26097c9f6197b0ef9/provinsi-di-yogyakarta-dalam-angka-2026.html |
| 35 | Provinsi Jawa Timur Dalam Angka **2025** (Vol. 48) — Tabel 1.1.1 (2024) & Tabel 3.1.1 kolom 2025 | 1102001.35 | 35000.25003 | edisi 2026: https://jatim.bps.go.id/id/publication/2026/02/27/19b010f5faca007f15a32d23/provinsi-jawa-timur-dalam-angka-2026.html (PDF tidak terindeks/terbuka saat riset; data diambil dari edisi 2025 resmi, seri proyeksi yang sama) |
| 36 | Provinsi Banten Dalam Angka 2026 (Vol. 26) | 1102001.36 | 36000.26003 | banten.bps.go.id (URL halaman tidak tercatat) |
| 51 | Provinsi Bali Dalam Angka 2026 (Vol. 50) | 1102001.51 | 51000.26005 | bali.bps.go.id (URL halaman tidak tercatat) |
| 52 | Provinsi Nusa Tenggara Barat Dalam Angka 2026 (Vol. 46) | 1102001.52 | 52000.26002 | https://ntb.bps.go.id/id/publication/2026/02/27/80026e558cf3e04646a79963/provinsi-nusa-tenggara-barat-dalam-angka-2026.html |
| 53 | Provinsi Nusa Tenggara Timur Dalam Angka 2026 (Vol. 42) | 1102001.53 | 53000.26005 | https://ntt.bps.go.id/id/publication/2026/02/27/d993a1b107b4d07b54afb390/provinsi-nusa-tenggara-timur-dalam-angka-2026.html |

## Basis luas (area_km2) — tidak seragam antarprovinsi

Tabel 1.1.1 BPS mengutip keputusan Kemendagri yang berbeda:

- **Kepmendagri 300.2.2-2138/2025** (25 April 2025): Jawa Barat, Jawa Tengah,
  DI Yogyakarta, Banten, Bali, NTT. (Keputusan ini diubah
  300.2.2-2430/2025 soal 4 pulau Aceh/Sumut — tidak relevan di kawasan ini.)
- **Kepmendagri 100.1.1-6117/2022** (9 November 2022): DKI Jakarta,
  Jawa Timur, NTB.

Presisi terbitan: Jawa Tengah dan DI Yogyakarta 3 desimal; provinsi lain
2 desimal. Dataset provinsi proyek (`statistik-v17.json`) memakai basis 2022
untuk semua provinsi agar konsisten dengan kepadatan BPS 2025, jadi total
luas provinsi dari dataset ini dapat berbeda untuk provinsi basis 2025
(mis. DKI Jakarta di sini 660,98 km² basis 2022; sumber basis 2025 menyebut
661,53 km²). Catatan kaki kepadatan pada beberapa publikasi (antara lain
Jawa Barat, Banten) masih menyebut basis lama meski Tabel 1.1.1 sudah basis
2025 — inkonsistensi internal publikasi; kepadatan tidak dihitung ulang di
dataset ini.

## Presisi penduduk

- Jiwa eksak: DKI Jakarta, Jawa Timur.
- Ribu jiwa 2 desimal (kelipatan 10 jiwa): Jawa Barat, Jawa Tengah,
  DI Yogyakarta, Banten, NTT.
- Ribu jiwa 1 desimal (kelipatan 100 jiwa): Bali, NTB.

Nilai ribu jiwa dikali 1.000 apa adanya; digit yang tidak diterbitkan tidak
dikarang. Karena itu jumlah komponen dapat berselisih kecil dari total
provinsi terbitan (lihat verifikasi).

## Verifikasi (2026-12-25)

JSON ter-parse; 160 entri; 160 kode unik; hitungan per provinsi sesuai
daftar di atas. Jumlah komponen vs total provinsi terbitan:

| Kode | Penduduk komponen | Total terbitan | Selisih | Luas komponen (km²) | Total terbitan | Selisih |
|---|---|---|---|---|---|---|
| 31 | 10.677.975 | 10.677.975 | 0 | 660,98 | 660,98 | 0 |
| 32 | 50.759.000 | 50.759.000 | 0 | 37.053,33 | 37.053,33 | 0 |
| 33 | 38.233.920 | 38.233.930 | −10 | 34.347,428 | 34.347,428 | 0 |
| 34 | 3.781.550 | 3.781.550 | 0 | 3.170,363 | 3.170,363 | 0 |
| 35 | 42.089.271 | 42.089.271 | 0 | 48.036,85 | 48.036,84 | +0,01 |
| 36 | 12.537.440 | 12.537.440 | 0 | 9.355,77 | 9.355,76 | +0,01 |
| 51 | 4.461.300 | 4.461.300 | 0 | 5.582,83 | 5.582,83 | 0 |
| 52 | 5.731.200 | 5.731.100 | +100 | 19.675,89 | 19.675,89 | 0 |
| 53 | 5.742.580 | 5.742.560 | +20 | 46.378,13 | 46.378,11 | +0,02 |

Selisih seluruhnya konsisten dengan pembulatan presisi terbitan di atas.

## Keraguan dan catatan

- **Jawa Timur** memakai edisi 2025 karena PDF edisi 2026 tidak
  terindeks/terbuka saat riset (halaman publikasinya ada, katalog
  1102001.35, no. publikasi 35000.26003, revisi 18 September 2026).
  Penduduknya seri proyeksi yang sama (pertengahan 2025, jiwa eksak, total
  42.089.271) dan luasnya basis Kepmendagri 2022 (total 48.036,84 km²).
  Sumber sekunder menyebut edisi 2026 beralih ke basis Kepmendagri
  300.2.2-2138/2025 (total ±48.055,876 km², mis. Banyuwangi 3.593,849) —
  belum terverifikasi dari tabel edisi 2026 sendiri, jadi tidak dipakai.
- **Varian nama ibu kota** (dataset mengikuti tabel BPS, varian dicatat di
  field `note`): Kab. Bekasi "Cikarang" (sumber lain "Cikarang Pusat");
  Kab. Blitar "Blitar" (pusat pemerintahan umumnya dikenal di Kanigoro);
  Kab. Kupang "Kupang" (umumnya dikenal Oelamasi); Sabu Raijua "Sabu Barat";
  Malaka "Malaka Tengah" (umumnya dikenal Betun).
- Tabel 3.1.1 DI Yogyakarta berjudul tahun "2021, 2025, 2026" tetapi kolom
  pertama adalah hasil SP2020 (catatan kaki tabel) — tampak salah ketik
  judul; kolom 2025 yang dipakai tidak terpengaruh.
- Catatan kaki NTB menulis nomor keputusan luas sebagai "100.1-1-6117" dan
  catatan kepadatannya menyebut Kepmendagri 050-145/2022; basis luas yang
  dipakai tetap seri 100.1.1-6117/2022 sesuai Tabel 1.1.1.
- Angka penduduk adalah **proyeksi**, bukan pencacahan; seri Dukcapil
  (administrasi kependudukan) dan SUPAS 2025 berbeda dan tidak dicampur.
  Daftar kabupaten/kota Wikipedia umumnya memakai luas Kepmendagri 2025
  tetapi penduduk Dukcapil — hanya dipakai sebagai petunjuk silang, bukan
  sumber nilai.
