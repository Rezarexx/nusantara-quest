# Sumber data sosial Nusantara Quest v2.0

Diakses 25 Desember 2026. Dataset: `sosial-v20.json` (38 provinsi, kode Kemendagri proyek, pencocokan berdasarkan nama).

## Field dan sumber

| Field | Periode | Nasional | Sumber resmi |
|---|---|---|---|
| `hdi` — IPM metode baru | 2026 | 76,59 | BPS, BRS IPM 2026 (5 Nov 2026); tabel https://www.bps.go.id/id/statistics-table/2/MjIwNyMy/metode-baru-indeks-pembangunan-manusia-ipm-menurut-provinsi-umur-harapan-hidup-hasil-long-form-sp2020.html |
| `poverty_rate_percent` — penduduk miskin (P0) | Maret 2026 | 8,07% | BPS, Profil Kemiskinan Maret 2026 (Susenas Maret 2026, 5 Agu 2026); tabel https://www.bps.go.id/id/statistics-table/2/MTkyIzI=/persentase-penduduk-miskin--p0--menurut-provinsi-dan-daerah.html |
| `open_unemployment_percent` — TPT | Agustus 2026 | 4,75% | BPS, Keadaan Ketenagakerjaan Agustus 2026 (Sakernas, BRS 113/11/Th. XXIX, 5 Nov 2026); tabel https://www.bps.go.id/id/statistics-table/2/NTQzIzI=/tingkat-pengangguran-terbuka--februari-2024.html |
| `mean_years_schooling` — rata-rata lama sekolah 25+ | 2026 | 9,16 tahun | BPS komponen IPM 2026; tabel https://www.bps.go.id/id/statistics-table/2/NDE1IzI=/metode-baru-rata-rata-lama-sekolah.html?year=2026 |
| `life_expectancy` — umur harapan hidup saat lahir | 2026 | 74,68 tahun | BPS komponen IPM 2026 (Long Form SP2020); tabel https://www.bps.go.id/id/statistics-table/2/MjIwNiMy/-metode-baru--umur-harapan-hidup-saat-lahir--uhh--hasil-long-form-sp2020.html |

Halaman tabel BPS tidak merender isi lewat pengambilan teks, jadi nilai per provinsi dibaca dari salinan tabel BPS yang sama (Dataloka untuk IPM/UHH/RLS/kemiskinan, Garuda Citizen untuk TPT) dan diverifikasi silang dengan rilis resmi serta pemberitaan angka nasional dan teratas/terbawah — semuanya cocok.

## Catatan keraguan

- **Kemiskinan Maret vs September:** yang dipakai Maret 2026, periode lengkap terbaru saat akses; September 2026 belum dirilis. Jangan mencampur Maret dan September (garis kemiskinan naik tiap periode, musim panen berbeda). Garis kemiskinan nasional Maret 2026 Rp669.235/kapita/bulan.
- **TPT musiman:** potret Sakernas Agustus 2026, bukan rata-rata tahunan; perbandingan adil adalah Agustus ke Agustus. TPT rendah (Bali 1,42%, Papua Pegunungan 1,83%) sebagian mencerminkan penyerapan informal/subsisten — bekerja 1 jam seminggu terakhir dihitung bekerja — bukan otomatis pekerjaan formal layak.
- **IPM pemekaran Papua:** Papua Selatan, Papua Tengah, Papua Pegunungan, dan Papua Barat Daya tercakup penuh sebagai provinsi tersendiri pada seri 2026. Angka Papua Barat/Papua sebelum pemekaran tidak sebanding dengan seri ini.
- **Komponen IPM:** umur harapan hidup memakai hasil Long Form SP2020 yang diproyeksikan; rata-rata lama sekolah adalah penduduk 25 tahun ke atas (seri 15+ berbeda dan tidak dipakai).
- **Harapan lama sekolah** per provinsi tidak dimasukkan: tabel lengkap 38 dari satu seri yang sama tidak terbaca utuh saat riset (nasional 13,34 tahun, 2026; DI Yogyakarta tertinggi 15,98).

## Sanity check

IPM tertinggi DKI Jakarta 85,88, terendah Papua Pegunungan 55,25. Kemiskinan tertinggi Papua Tengah 30,41%, terendah Bali 3,44%. TPT tertinggi Papua 7,12%, terendah Bali 1,42%. RLS tertinggi DKI Jakarta 11,76 tahun, terendah Papua Pegunungan 4,31 tahun. UHH tertinggi DKI Jakarta 76,44 tahun, terendah Papua Pegunungan 67,72 tahun.
