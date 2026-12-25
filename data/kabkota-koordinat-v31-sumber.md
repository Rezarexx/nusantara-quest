# Sumber koordinat ibu kota kabupaten/kota v3.1

Diakses 2026-12-25. Dataset acuan: `kabkota-v30.json` (514 kabupaten/kota); `code`, `name`, dan `capital` di file hasil mengikuti dataset acuan.

## Sumber

- API Wilayah Indonesia emsifa v2, endpoint per provinsi:
  `https://www.emsifa.com/api-wilayah-indonesia/v2/regencies/{kode_provinsi}.json`
  (38 provinsi; tiap baris berisi `id`, `name`, `capital`, `lat`, `lng`).
- Repo: https://github.com/emsifa/api-wilayah-indonesia — agregator/pre-renderer JSON statis.
  Menurut README-nya, data rich provinsi/kab-kota (termasuk `ibukota`, `lat/lng`) berasal dari
  repo `cahyadsn/wilayah`; rujukan wilayah Kepmendagri 300.2.2-2430/2025.
- Lisensi: MIT, baik repo emsifa maupun repo sumber cahyadsn (bebas pakai personal/komersial,
  cantumkan atribusi sumber data bila diterbitkan ulang).

## Metode pencocokan

- Koordinat dibulatkan 4 desimal (cukup untuk pin peta), WGS84.
- 36 provinsi: kode API cocok langsung dengan kode dataset acuan.
- **DKI Jakarta dan NTT**: urutan kode sumber (Kemendagri) berbeda dari kode dataset acuan
  (mis. Jakarta Pusat 31.71 di sumber vs 31.73 di acuan; Kab. Kupang 53.01 di sumber vs
  Sumba Barat 53.01 di acuan). Baris kedua provinsi ini dicocokkan lewat nama daerah + jenis
  kabupaten/kota, dan diberi `note` berisi kode sumbernya. Total 28 baris ter-remap.
- Verifikasi nama pada provinsi yang datanya diambil ulang dengan nama lengkap
  (Aceh, DKI, DIY, Bali, NTB, NTT, Maluku–Papua) menunjukkan ketidakcocokan nama-kode hanya
  di DKI dan NTT.

## Verifikasi

- 514 baris, 514 kode unik, persis himpunan kode dataset acuan, tanpa null.
- Rentang lat −10,7578..5,8927; lng 95,3178..140,7733 (dalam batas −11..6,5 dan 94..142).
- Contoh: Kab. Bogor/Cibinong −6,4795, 106,8247; Merauke −8,5087, 140,4097;
  Banda Aceh 5,55, 95,3178; Sumba Barat/Waikabubak −9,6473, 119,3940 (remap dari kode sumber 53.12);
  Jakarta Pusat/Menteng −6,1729, 106,8187 (remap dari 31.71).

## Keraguan / caveat

- Menurut FAQ sumber, lat/lng provinsi/kab-kota berasal dari Google Maps: ini penanda
  ibu kota/pusat pemerintahan dari agregator terbuka, **bukan** titik resmi BIG/Kemendagri
  dan bukan centroid wilayah. Akurasi tingkat pin peta, bukan survei.
- 19 baris nama ibu kota sumber berbeda dari acuan (varian ejaan seperti Muntok/Mentok,
  nama kecamatan pusat pemerintahan seperti Tarogong Kidul untuk Garut, Kanigoro untuk
  Kab. Blitar, Ujoh Bilang untuk Mahakam Ulu, atau capital kosong untuk Kepulauan Tanimbar);
  baris-baris itu diberi `note`. Koordinatnya tetap penanda pusat pemerintahan sumber,
  yang dalam beberapa kasus bisa bergeser dari nama ibu kota versi acuan
  (mis. Lebong: Tubei vs Muara Aman; Nias Barat: Sirombu vs Lahomi).
- Bila nanti butuh titik resmi, ambil dari BIG (BATASWILAYAH) atau Gazeter Republik Indonesia.
