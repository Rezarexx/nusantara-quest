# Sumber data kabupaten/kota Sumatra

Dataset: `kabkota-sumatra.json` — 154 kabupaten/kota, 10 provinsi
(11 Aceh 23, 12 Sumatera Utara 33, 13 Sumatera Barat 19, 14 Riau 12,
15 Jambi 11, 16 Sumatera Selatan 17, 17 Bengkulu 10, 18 Lampung 15,
19 Kepulauan Bangka Belitung 7, 21 Kepulauan Riau 7).
Diakses 2026-12-25. Seluruh field terisi; tidak ada `null`.

## Sumber per field

- **code, name, type**: kode Kemendagri kabupaten/kota menurut
  Kepmendagri 300.2.2-2138/2025 (kabupaten `.01` dst., kota `.71` dst.);
  awalan kode sama dengan `province_code` proyek untuk kawasan ini.
  Daftar kode diakses lewat transkripsi daftar wilayah yang menyatakan
  bersumber dari keputusan tersebut, dan pemetaan Aceh serta Sumatera
  Utara disilang-cek dengan cuplikan dokumen Kemendagri resmi
  (api-otda.kemendagri.go.id) — cocok. Lampiran resmi keputusan itu
  sendiri tidak dibuka langsung. **Kode BPS pada tabel Dalam Angka
  berbeda urutan/nomornya** (mis. tabel Aceh mulai dari Simeulue padahal
  Kemendagri 11.01 = Aceh Selatan; Dumai kode BPS 73, Kemendagri 14.72)
  dan tidak dipakai. Nama resmi tanpa awalan Kabupaten/Kota.
- **capital, area_km2**: Tabel 1.1.1 "Luas Daerah dan Jumlah Pulau
  Menurut Kabupaten/Kota" pada publikasi BPS provinsi di bawah (kolom
  ibu kota dan luas km²), kecuali Kepulauan Bangka Belitung (lihat
  catatan provinsi itu). Untuk kota, `capital` diisi nama kota itu
  sendiri: tabel Aceh menulis "-" untuk ibu kota kota, dan tabel
  Sumatera Barat menulis ibu kota Padang "Koto Tangah" (kecamatan pusat
  pemerintahan).
- **population**: **proyeksi penduduk pertengahan tahun (Juni) 2025
  hasil Sensus Penduduk 2020** (seri Proyeksi Penduduk Indonesia
  2020–2050; Aceh dan Kepulauan Riau menyebut seri provinsi 2020–2035 —
  basis SP2020 yang sama). Sembilan provinsi dari Tabel 3.1.1 publikasi
  yang sama, kolom 2025 (Kepulauan Riau dari Tabel 3.1.3 kolom Jumlah
  2025, presisi ribu jiwa 2 desimal, lebih halus daripada Tabel 3.1.1
  yang 1 desimal); Kepulauan Bangka Belitung dari buku proyeksi BPS
  (lihat di bawah). Bukan data Dukcapil/Kemendagri — banyak daftar
  sekunder berlabel "penduduk 2025" sebenarnya memakai angka Dukcapil
  semesteran (mis. Kabupaten Bangka 339.786 per 30 Juni 2025) dan tidak
  dicampur ke dataset ini. Bukan SUPAS 2025, dan kolom proyeksi 2026
  yang ikut tercetak di beberapa tabel tidak dipakai.

## Publikasi per provinsi

Semua "Provinsi … Dalam Angka 2026" BPS provinsi, umumnya rilis
27 Februari 2026, kecuali Kepulauan Bangka Belitung.

| Kode | Publikasi (BPS provinsi) | Katalog | No. Publikasi | Halaman publikasi |
|---|---|---|---|---|
| 11 | Provinsi Aceh Dalam Angka 2026 | 1102001.11 | 11000.2603 | aceh.bps.go.id (URL halaman tidak tercatat) |
| 12 | Provinsi Sumatera Utara Dalam Angka 2026 | 1102001.12 | 12000.26006 | sumut.bps.go.id (URL halaman tidak tercatat) |
| 13 | Provinsi Sumatera Barat Dalam Angka 2026 | 1102001.13 | 13000.26009 | sumbar.bps.go.id (URL halaman tidak tercatat) |
| 14 | Provinsi Riau Dalam Angka 2026 | 1102001.14 | 14000.26007 | https://riau.bps.go.id/id/publication/2026/02/27/b759cb7340902bbc1cfd0881/provinsi-riau-dalam-angka-2026.html |
| 15 | Provinsi Jambi Dalam Angka 2026 | 1102001.15 | 15000.26003 | jambi.bps.go.id (URL halaman tidak tercatat) |
| 16 | Provinsi Sumatera Selatan Dalam Angka 2026 (revisi 7 Apr 2026) | 1102001.16 | 16000.26002 | https://sumsel.bps.go.id/id/publication/2026/02/27/4df9fbd92376ade24700fe50/provinsi-sumatera-selatan-dalam-angka-2026.html |
| 17 | Provinsi Bengkulu Dalam Angka 2026 (revisi 10 Okt 2026) | 1102001.17 | 17000.26003 | https://bengkulu.bps.go.id/id/publication/2026/02/27/e88365b132a61801d481aedb/provinsi-bengkulu-dalam-angka-2026.html |
| 18 | Provinsi Lampung Dalam Angka 2026 (revisi 27 Okt 2026) | 1102001.18 | 18000.26006 | https://lampung.bps.go.id/id/publication/2026/02/27/71de40a96c9fb7130aae19e3/provinsi-lampung-dalam-angka-2026.html |
| 19 | Lihat catatan Kepulauan Bangka Belitung di bawah | — | — | https://babel.bps.go.id/id/publication/2026/02/27/cc67bfc7b99d87250a0a6d60/provinsi-kepulauan-bangka-belitung-dalam-angka-2026.html |
| 21 | Provinsi Kepulauan Riau Dalam Angka 2026 | 1102001.21 | 21000.26004 | https://kepri.bps.go.id/id/publication/2026/02/27/c1db1f3c794e5e10b2643cac/provinsi-kepulauan-riau-dalam-angka-2026.html |

### Kepulauan Bangka Belitung (19) — jalan akses berbeda

PDF *Provinsi Kepulauan Bangka Belitung Dalam Angka 2026* (katalog
1102001.19, no. publikasi 19000.26002, rilis 27 Februari 2026, revisi
18 April 2026) tidak dapat diekstrak teksnya saat riset (unduhan
mengembalikan respons kosong) dan tidak diulang. Pengganti resmi yang
dipakai, seri yang sama:

- **population**: BPS Provinsi Kepulauan Bangka Belitung, *Proyeksi
  Penduduk Kabupaten/Kota Provinsi Kepulauan Bangka Belitung 2020–2035
  Hasil Sensus Penduduk 2020* (2023; katalog 2101041.19, no. publikasi
  19000.2322), Tabel 3.1, kolom 2025, jiwa eksak. Ini seri proyeksi
  yang dikutip tabel Dalam Angka (nilai 2024 pada Dalam Angka 2025
  konsisten dengan buku ini). Total provinsi 1.550.821 jiwa.
- **capital, area_km2**: BPS Provinsi Kepulauan Bangka Belitung,
  *Provinsi Kepulauan Bangka Belitung Dalam Angka 2025* (no. publikasi
  19000.24002), Tabel 1.1.1 tahun 2024. Sumber tabel menyebut Biro
  Pemerintahan Setda Provinsi dan Kepmendagri 300.2.2-2430/2025
  (23 Juni 2025), tetapi nilai dan totalnya (16.690,13 km²) sama dengan
  basis Kepmendagri 100.1.1-6117/2022. Kepadatan penduduk 2026 pada
  cuplikan sekunder yang mengutip Dalam Angka 2026 menyiratkan luas
  yang sama, jadi luas edisi 2026 tampaknya tidak berubah; tetap saja
  ini belum terverifikasi langsung dari edisi 2026. Header halaman
  dalam PDF edisi ini sebagian masih tertulis "Dalam Angka 2024".
  Tabel sekunder lain yang mengklaim total luas 16.618,13 km² dan
  penduduk pertengahan 2025 total 1.555.196 tidak konsisten dengan seri
  proyeksi BPS dan tidak dipakai.

## Basis luas (area_km2) — tidak seragam antarprovinsi

Tabel 1.1.1 BPS mengutip keputusan Kemendagri yang berbeda:

- **Kepmendagri 300.2.2-2138/2025** (25 April 2025): Sumatera Utara,
  Sumatera Barat, Riau, Jambi, Sumatera Selatan, Bengkulu, Lampung,
  Kepulauan Riau. Sumatera Barat juga menyebut surat BIG
  B-16.10/DIGD-BIG/IGD.04.04/12/2024 tanggal 16 Desember 2024.
- **Kepmendagri 100.1.1-6117/2022** (9 November 2022): Aceh.
- **Kepulauan Bangka Belitung**: sumber tabel menyebut Kepmendagri
  300.2.2-2430/2025, nilai sama dengan basis 2022 (lihat di atas).

Presisi terbitan: Aceh, Sumatera Utara, Sumatera Barat, Sumatera
Selatan, Lampung 3 desimal; Riau, Jambi, Bengkulu, Kepulauan Bangka
Belitung, Kepulauan Riau 2 desimal. Dataset provinsi proyek
(`statistik-v17.json`) memakai basis 2022 untuk semua provinsi, jadi
total luas provinsi dari dataset ini dapat sedikit berbeda (mis.
Sumatera Utara 72.437,755 km² di sini vs 72.460,74 km² basis 2022).
Catatan kaki kepadatan pada beberapa publikasi masih menyebut basis
luas lama (2019/2022) dan kolom kepadatannya kadang tidak konsisten
dengan penduduk/luas (antara lain Aceh, Sumatera Selatan) — kepadatan
tidak diambil dan tidak dihitung ulang di dataset ini.

## Presisi penduduk (population)

- **Jiwa eksak**: Sumatera Utara, Sumatera Selatan, Kepulauan Bangka
  Belitung.
- **Ribu jiwa 1 desimal** (kelipatan 100 jiwa): Aceh.
- **Ribu jiwa 2 desimal** (kelipatan 10 jiwa): Sumatera Barat, Riau,
  Jambi, Bengkulu, Lampung, Kepulauan Riau.

Nilai ribu jiwa dikali 1.000 apa adanya, tanpa mengarang digit satuan.

## Verifikasi

Jumlah baris per provinsi sesuai tabel di kepala file (total 154;
kabupaten/kota: Aceh 18/5, Sumatera Utara 25/8, Sumatera Barat 12/7,
Riau 10/2, Jambi 9/2, Sumatera Selatan 13/4, Bengkulu 9/1, Lampung
13/2, Kepulauan Bangka Belitung 6/1, Kepulauan Riau 5/2). Kode unik
154/154, awalan kode sama dengan `province_code`, `type` hanya
`kabupaten`/`kota`, tidak ada field kosong/null.

Jumlah komponen vs total provinsi tercetak pada tabel sumber:

| Kode | Penduduk komponen | Total tercetak | Selisih | Luas komponen (km²) | Total tercetak (km²) | Selisih |
|---|---:|---:|---:|---:|---:|---:|
| 11 | 5.625.900 | 5.626.000 | −100 | 56.834,746 | 56.834,746 | 0 |
| 12 | 15.785.839 | 15.785.839 | 0 | 72.437,755 | 72.437,755 | 0 |
| 13 | 5.914.280 | 5.914.300 | −20 | 42.107,674 | 42.107,674 | 0 |
| 14 | 6.811.180 | 6.811.160 | +20 | 89.900,78 | 89.900,78 | 0 |
| 15 | 3.768.490 | 3.768.480 | +10 | 49.023,05 | 49.023,04 | +0,01 |
| 16 | 8.928.515 | 8.928.515 | 0 | 86.771,918 | 86.771,918 | 0 |
| 17 | 2.138.060 | 2.138.040 | +20 | 20.122,22 | 20.122,21 | +0,01 |
| 18 | 9.522.900 | 9.522.910 | −10 | 33.570,758 | 33.570,758 | 0 |
| 19 | 1.550.821 | 1.550.821 | 0 | 16.690,13 | 16.690,13 | 0 |
| 21 | 2.213.460 | 2.213.460 | 0 | 8.170,37 | 8.170,38 | −0,01 |

Selisih penduduk adalah pembulatan ribu jiwa; selisih luas pembulatan
2 desimal.

## Keraguan dan catatan

- **Luas Padang Lawas Utara = Padang Lawas**: Tabel 1.1.1 BPS Sumatera
  Utara mencetak keduanya persis 3.914,413 km² dan jumlah komponen
  tetap sama dengan total provinsi. Kolom kepadatan 2025 menyiratkan
  luas Padang Lawas Utara sekitar 3.945 km², sedangkan satu sumber
  sekunder yang mengutip Kepmendagri 300.2.2-2138/2025 juga memberi
  3.914,41 km². Nilai tercetak dipertahankan apa adanya dan ditandai
  pada field `note`; tidak dikoreksi sendiri.
- **Ibu kota yang menyimpang dari tabel BPS** (ditandai `note`):
  Aceh Selatan Tapaktuan (BPS: "Tapak Tuan"; nama diperbaiki UU
  No. 12 Tahun 2024), Nias Gido (BPS Sumatera Utara masih menulis
  Gunungsitoli; PP No. 30 Tahun 2016), Mesuji Wiralaga Mulya (BPS
  Lampung menulis "Mesuji", nama kecamatan; UU No. 49 Tahun 2008
  Pasal 7), Bengkulu Utara Arga Makmur (BPS: "Kota Arga Makmur"),
  Padang (BPS: "Koto Tangah").
- **Varian ejaan** yang mengikuti BPS provinsi masing-masing dan
  ditandai `note`: Kota Jantho/Janthoe, Suka Makmue/Suka Makmur,
  Karang Baru/Kota Kualasimpang (daftar lama), Raya/Pematang Raya,
  Lima Puluh/Limapuluh, Batang Hari/Batanghari, Muara Dua/Muaradua,
  Lubuk Linggau, Panaragan/Panaragan Jaya, Sungai Liat/Sungailiat,
  Tanjung Pandan/Tanjungpandan, Pangkal Pinang/Pangkalpinang,
  Tanjungpinang/Tanjung Pinang. Sumatera Selatan menyingkat
  "OKU Selatan/OKU Timur"; nama ditulis penuh Ogan Komering Ulu
  Selatan/Timur.
- **Salah tulis judul tabel sumber**: Tabel 1.1.1 Jambi berjudul 2024
  tetapi sumbernya Kepmendagri 300.2.2-2138/2025; Tabel 3.1.1 Sumatera
  Selatan berjudul "2020, 2024, dan 2026" tetapi kolom penduduk yang
  tercetak 2020, 2025, 2026; judul Tabel 3.1.1 Riau menyebut 2024 yang
  tidak ada kolomnya. Kolom 2025 yang dipakai teridentifikasi dari
  kepala kolom dan catatan tabel masing-masing.
- **Kepulauan Riau**: persentase luas Lingga pada Tabel 1.1.1 tercetak
  26,06% padahal 2.173,63/8.170,38 = 26,60% (salah ketik persentase,
  luasnya sendiri konsisten dengan total). Tabel 3.1.3 mencetak
  penduduk laki-laki Kepulauan Anambas 2026 "23,36" ribu yang tampak
  salah ketik; kolom Jumlah 2025 yang dipakai konsisten.
- **Kepulauan Bangka Belitung** belum terverifikasi langsung dari
  Dalam Angka 2026 (lihat jalan akses di atas); penduduk dan luasnya
  dari publikasi BPS resmi seri yang sama, bukan dari tabel sekunder.
- Penduduk adalah **proyeksi**, bukan pencacahan; angka Dukcapil dan
  SUPAS 2025 adalah seri berbeda dan akan memberi nilai lain.
