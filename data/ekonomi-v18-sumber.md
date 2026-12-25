# Sumber Data Ekonomi Nusantara Quest v1.8

Diakses 25 Desember 2026. Dataset: `ekonomi-v18.json` (38 provinsi, kode Kemendagri proyek; pencocokan berdasarkan nama provinsi karena kode BPS untuk Papua berbeda).

## 1. `grdp_per_capita_idr` — PDRB per kapita ADHB, 2025

- **Sumber utama:** BPS, *Produk Domestik Regional Bruto Provinsi-Provinsi di Indonesia Menurut Lapangan Usaha 2021–2025* (No. publikasi 07100.26001, rilis 13 April 2026), Tabel 3 PDRB per kapita atas dasar harga berlaku. Satuan sumber ribu rupiah/orang/tahun; dataset mengonversi ke rupiah (kelipatan Rp1.000).
- **Status angka:** 2025 sangat sementara (**), 2024 sementara (*); dapat direvisi BPS.
- **Bacaan tabel lengkap 38 provinsi:** https://investinasia.id/blog/richest-state-province-in-indonesia-for-business/ (mengutip Tabel 3 BPS di atas) dan https://newsy.in/statistics/indonesia-provinces-by-gdp-2025/ (publikasi BPS yang sama). Tabel distribusi PDRB BPS: https://www.bps.go.id/id/statistics-table/2/Mjg5IzI=/seri-2010-distribusi-pdrb-terhadap-seluruh-provinsi-indonesia-atas-dasar-harga-berlaku-menurut-provinsi-persen.html
- **Acuan nasional:** PDB per kapita 2025 Rp83,7 juta.
- **Catatan tafsir:** ini output ekonomi daerah dibagi jumlah penduduk, **bukan pendapatan rumah tangga**. Daerah tambang/migas (Kalimantan Timur/Utara, Riau, Papua Barat, Sulawesi Tengah, Papua Tengah, Maluku Utara) tinggi karena nilai produksi, bukan berarti warganya kaya; Jakarta termasuk output pekerja komuter dari luar provinsi.

## 2. `economic_growth_percent` — pertumbuhan ekonomi, 2025

- **Sumber utama:** publikasi BPS PDRB provinsi 2021–2025 yang sama; laju PDRB ADHK tahun dasar 2010, c-to-c, angka sangat sementara. Pertumbuhan nasional 2025: 5,11%.
- **Bacaan tabel lengkap:** SIMREG Bappenas https://simreg.bappenas.go.id/home/pemantauan/lpe dicocokkan dengan tabel provinsi dari publikasi BPS di https://newsy.in/statistics/indonesia-provinces-by-gdp-2025/ — 38 nilai cocok.
- **Outlier yang harus diberi konteks di UI:** Maluku Utara +34,17% (nikel dan smeltir, tahun kelima dua digit), Sulawesi Tengah +8,47% (nikel), Papua Tengah −21,80% (satu-satunya kontraksi; tanpa pertambangan ekonominya tumbuh +3,16%). Angka-angka ini gerak sektor tambang, bukan penghasilan warga umum.

## 3. `minimum_wage_idr` — UMP per bulan, 2026

- **Sumber:** Keputusan Gubernur tiap provinsi berdasarkan PP 49/2025, berlaku 1 Januari–31 Desember 2026; dihimpun dari dataset Kemnaker 2026 di katalog data pemerintah (data.go.id) sebagaimana ditabelkan di https://remotepeople.com/countries/indonesia/employer-of-record/minimum-wage/ dan dicocokkan dengan daftar 38 provinsi lain (mis. https://pajakku.com/artikel/daftar-ump-2026-terlengkap-di-38-provinsi-indonesia).
- **Kenapa bukan 2027:** UMP 2027 sudah diumumkan sebagian besar provinsi per Desember 2026 (daftar Kemnaker via detikFinance 9 Desember 2026), tetapi Papua Pegunungan belum terkonfirmasi SK-nya dan angka yang beredar (Rp4.285.850) lebih rendah dari 2026; seri lengkap terverifikasi adalah 2026.
- **Kasus khusus:**
  - Aceh sempat tertunda penetapannya karena bencana akhir 2025 (Kemnaker sempat menyebut tetap memakai UMP 2025), lalu ditetapkan Rp3.932.552 melalui Keputusan Gubernur Aceh Nomor 500.15.14.1/1488/2025, berlaku surut 1 Januari 2026.
  - Papua Tengah tidak naik: tetap Rp4.285.848.
  - Papua Pegunungan Rp4.508.714 (Keputusan Gubernur Papua Pegunungan No. 55/KEP/2025 menurut himpunan SK; Kemnaker mencatat angka yang sama).
  - Papua Selatan beredar dua versi: pemberitaan awal Rp4.508.850 vs dataset Kemnaker/Pajakku Rp4.508.100 (naik 5,19%). Dataset memakai **Rp4.508.100** mengikuti dataset Kemnaker; selisihnya Rp750.
- **Catatan tafsir:** UMP adalah lantai upah provinsi bagi pekerja masa kerja <1 tahun. UMK kabupaten/kota dan upah minimum sektoral dapat lebih tinggi (mis. UMK Kota Bekasi jauh di atas UMP Jawa Barat), jadi UMP bukan upah yang diterima semua pekerja di provinsi itu.

## 4. `average_wage_idr` — rata-rata upah bersih buruh, Februari 2026 (opsional, lengkap)

- **Sumber utama:** BPS Sakernas Februari 2026, *Keadaan Pekerja di Indonesia Februari 2026*, lampiran rata-rata upah/gaji bersih sebulan buruh/karyawan/pegawai menurut provinsi. Nasional Rp3.287.675.
- **Bacaan tabel lengkap 38 provinsi:** https://datastat.id/rata-rata-gaji-indonesia/ (mengutip lampiran BPS tersebut). Tabel BPS terkait: https://www.bps.go.id/id/statistics-table/2/MTUyMSMy/rata-rata-upah-gaji-rupiah.html
- **Kenapa Februari 2026, bukan Agustus 2026:** edisi Agustus 2026 sudah rilis (nasional Rp3.415.988, Jakarta Rp5.913.709, Jawa Tengah terendah ±Rp2,54 juta), tetapi rincian 38 provinsi belum terbaca utuh dari dokumen BPS saat riset; edisi Februari 2026 lengkap dan terverifikasi.
- **Catatan tafsir:** hanya buruh/karyawan/pegawai penerima upah; petani, berusaha sendiri, dan pekerja bebas tidak masuk (rata-rata semua pekerja Februari 2026 lebih rendah, Rp2.967.030). Rata-rata provinsi mencerminkan komposisi sektor — Papua Tengah tinggi karena tambang, Jakarta karena kantor pusat/keuangan — bukan upah untuk pekerjaan yang sama.
- Pengeluaran per kapita (Susenas/IPM) **tidak** dimasukkan: seri lengkap 38 provinsi tahun terbaru tidak terbaca utuh dari satu tabel resmi saat riset, jadi tidak dipaksakan.

## Verifikasi

- 38 provinsi, 38 kode unik, tidak ada field kosong, JSON ter-parse.
- Sanity check sesuai harapan: PDRB per kapita tertinggi DKI Jakarta (Rp367.687.000), lalu Kalimantan Timur dan Kalimantan Utara; terendah Papua Pegunungan (Rp19.111.000). UMP tertinggi DKI Jakarta (Rp5.729.876), terendah Jawa Barat (Rp2.317.601). Pertumbuhan tertinggi Maluku Utara (+34,17%), terendah Papua Tengah (−21,80%). Rata-rata upah tertinggi DKI Jakarta (Rp5.229.472), terendah Jawa Tengah (Rp2.462.759).

## Keraguan utama

1. PDRB 2025 angka sangat sementara; peringkat berdekatan (mis. Kalimantan Timur vs Kalimantan Utara, selisih Rp121.000) bisa berubah setelah revisi BPS.
2. Provinsi pemekaran Papua 2022 tercakup penuh, tetapi seri PDRB BPS keempatnya baru mulai 2023 dan deret Papua/Papua Barat lama terputus; perbandingan lintas pemekaran harus diberi peringatan.
3. Halaman tabel BPS tidak selalu merender isi via pengambilan teks; nilai dibaca dari salinan tabel publikasi BPS yang sama lalu dicocokkan antar dua bacaan independen (PDRB per kapita dan pertumbuhan) — transparan dicatat di sini.
4. UMP 2027 akan menggantikan seri 2026 mulai 1 Januari 2027; perbarui dataset setelah SK Papua Pegunungan terkonfirmasi.
