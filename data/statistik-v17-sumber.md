# Sumber Statistik Provinsi v1.7 — Nusantara Quest

Diakses 25 Desember 2026. Dataset: `statistik-v17.json` (38 provinsi, kode Kemendagri sesuai proyek: 91 Papua Barat, 92 Papua).

## Tahun data dan pilihan seri

- **Tahun data utama: 2025** (pertengahan tahun/Juni), seri proyeksi BPS yang lengkap untuk 38 provinsi. Ini lebih baru dari contoh awal (Statistik Indonesia 2025 untuk 2024) dan konsisten satu seri untuk population, density, sex_ratio, dan growth_rate_percent.
- Bukan SUPAS 2025 dan bukan Dukcapil: keduanya seri berbeda (lihat catatan keraguan) dan tidak dicampur.

## Per field

### population, density, sex_ratio, growth_rate_percent
- Sumber: BPS, tabel “Penduduk, Laju Pertumbuhan Penduduk, Distribusi Persentase Penduduk, Kepadatan Penduduk, Rasio Jenis Kelamin Penduduk Menurut Provinsi, 2025”.
- URL: https://www.bps.go.id/id/statistics-table/3/V1ZSbFRUY3lTbFpEYTNsVWNGcDZjek53YkhsNFFUMDkjMyMwMDAw/jumlah-penduduk--laju-pertumbuhan-penduduk--distribusi-persentase-penduduk--kepadatan-penduduk--rasio-jenis-kelamin-penduduk-menurut-provinsi.html?year=2025
- Metode menurut catatan kaki BPS: Hasil Proyeksi Penduduk Indonesia 2020–2050 hasil Sensus Penduduk 2020 (pertengahan tahun/Juni). Laju pertumbuhan dihitung dari penduduk September 2020 ke Juni 2025 (rata-rata per tahun, bukan year-on-year). Luas provinsi untuk kepadatan berdasarkan Kepmendagri Nomor 100.1.1-6117 Tahun 2022 (9 November 2022).
- Satuan sumber: ribu jiwa, 1 desimal. `population` = ribu jiwa × 1.000 (kelipatan 100 jiwa). `density` = jiwa/km² bilangan bulat resmi BPS. `sex_ratio` = laki-laki per 100 perempuan. `growth_rate_percent` = persen per tahun.
- Catatan akses: halaman tabel BPS tidak merender isi tabel pada pengambilan teks (konten dimuat JavaScript), jadi nilai dibaca dari salinan tabel BPS yang sama dan diverifikasi silang: (1) total provinsi vs total resmi BPS, (2) density = round(population/area_km2) untuk 38/38 provinsi, (3) angka provinsi yang sama dilaporkan media data dari tabel BPS 2025 yang sama (mis. Jawa Barat 50.759,0 ribu jiwa, kepadatan 1.370; DKI Jakarta 16.155/km²; Papua Selatan 549,7 ribu jiwa, 5/km²; Kalimantan Timur laju 2,67%).

### area_km2
- Sumber: BPS, “Luas Daerah dan Jumlah Pulau Menurut Provinsi, 2024” (tabel yang sama dimuat sebagai tabel 1.1.1 dalam Statistik Indonesia 2025), luas berdasarkan Kepmendagri Nomor 100.1.1-6117 Tahun 2022. Basis ini sengaja dipilih agar sama dengan penyebut kepadatan BPS 2025.
- URL seri tabel BPS: https://www.bps.go.id/id/statistics-table/3/VUZwV01tSlpPVlpsWlRKbmMxcFhhSGhEVjFoUFFUMDkjMw==/luas-daerah-dan-jumlah-pulau-menurut-provinsi.html?year=2025 (edisi 2025 seri ini sudah memakai basis Kepmendagri 2025; nilai dataset ini edisi 2024).
- Nilai 38 provinsi diverifikasi silang dari publikasi ulang daftar luas 2024 (total Indonesia 1.892.410,09 km²): https://dataloka.id/humaniora/2116/daftar-provinsi-terluas-di-indonesia-2024-kalteng-teratas/
- Definisi: luas daerah/wilayah daratan administratif provinsi (km², 2 desimal), bukan luas total termasuk perairan laut teritorial.

## Verifikasi

- 38 provinsi, 38 kode unik, tidak ada field wajib kosong; JSON ter-parse.
- Jumlah population 38 provinsi: **284.438.600** vs total resmi BPS **284.438.800** — selisih −200 jiwa (−0,2 ribu), murni pembulatan ribu jiwa per provinsi.
- Jumlah area_km2: **1.892.410,11 km²** vs total resmi **1.892.410,09 km²** — selisih +0,02 km² pembulatan 2 desimal.
- density resmi BPS sama dengan round(population/area_km2) untuk seluruh 38 provinsi.
- Sanity check: terpadat DKI Jakarta 16.155/km² (jauh di atas Jawa Barat 1.370), terjarang Papua Selatan 5, Papua Barat 10, Kalimantan Utara 11, Papua 13, Papua Barat Daya 16, Kalimantan Tengah 19/km². Penduduk terbanyak Jawa Barat 50.759.000, tersedikit Papua Selatan 549.700. Terluas Kalimantan Tengah 153.443,91 km², tersempit DKI Jakarta 660,98 km².

## Catatan keraguan

- **Proyeksi, bukan pencacahan.** SUPAS 2025 (Survei Penduduk Antar Sensus, dirilis BPS 5 Mei 2026) mencatat total nasional 284.667.253 jiwa dan angka provinsi yang sedikit berbeda (mis. Jawa Barat ±51,16 juta). Dataset ini tetap seri proyeksi agar density/sex_ratio/laju satu paket konsisten; bila UI menyebut “penduduk 2025”, label yang jujur adalah “proyeksi BPS pertengahan 2025”.
- **Dukcapil berbeda.** Data administrasi Kemendagri/Dukcapil lebih tinggi (semester II 2025: 288.315.089 jiwa) karena berbasis registrasi kependudukan; tidak dicampur.
- **Luas versi baru ada.** Kepmendagri 300.2.2-2138/2025 dan penghitungan BIG (surat 16 Desember 2024) memberi luas sedikit berbeda, total 1.890.179,78 km² (mis. Papua 81.383,32 vs 82.680,96 km²; Papua Pegunungan 52.508,66 vs 51.213,33 km²; DKI Jakarta 661,53 vs 660,98 km²; Kepulauan Riau 8.170,38 vs 8.269,71 km²). BPS tabel luas 2025 memakai basis baru itu. Bila nanti area diganti ke basis 2025, density resmi 2025 tidak lagi persis sama dengan population/area untuk sebagian provinsi — ganti ketiganya sebagai satu paket atau hitung ulang density dan tandai sebagai hitungan.
- **Pemekaran Papua 2022** (Papua Selatan, Papua Tengah, Papua Pegunungan, Papua Barat Daya) sudah provinsi tersendiri di kedua tabel sumber; tidak ada nilai gabungan Papua lama.
- **Pembulatan:** population kelipatan 100 jiwa; density bilangan bulat (provinsi sangat jarang seperti Papua Selatan tampil 5/km² padahal hitungan kasarnya ±4,7). Untuk perbandingan antarprovinsi yang sangat jarang, tampilkan juga population dan area agar tidak menyesatkan.
- Field persentase penduduk perkotaan tidak dimasukkan: tidak ditemukan lengkap 38 provinsi dari seri BPS yang sama untuk 2025 pada riset ini, jadi tidak dipaksakan.
