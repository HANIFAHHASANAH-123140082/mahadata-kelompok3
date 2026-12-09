# Analisis Perubahan Porsi Ulasan Negatif, Tema Keluhan, dan Klasifikasi Ulasan Aplikasi Tokopedia (2019–2024)

Tugas Besar Mata Kuliah **Mahadata (IF25-40402)** — Program Studi Teknik Informatika, Institut Teknologi Sumatera (ITERA).

## 1. Anggota Kelompok 3
| No | Nama Lengkap | NIM | Akun GitHub | Peran Utama |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Hanifah Hasanah | 123140082 | `@HANIFAHHASANAH-123140082` | Koordinator Kelompok |
| 2 | Mega Zayyani | 123140180 | `@01-123140180-MegaZayyani` | Data Engineer |
| 3 | Fanisa Aulia Safitri | 123140121 | `@Applepi121` | Analisis dan Model |
| 4 | Afrilia Dwi Amnesti | 123140079 | `@AfriliaDwiAmnesti` | Visualisasi dan Kinerja |

## 2. Ringkasan Proyek
**Apa yang dikerjakan.** Proyek ini membangun satu pipeline data *end-to-end* untuk menganalisis 1.192.500 ulasan aplikasi Tokopedia di Google Play (Agustus 2019 – September 2024). Alurnya: data masuk (ingesti), disimpan, diproses dengan Spark, dianalisis dan dimodelkan dengan machine learning, lalu ditampilkan sebagai dasbor dan rekomendasi keputusan.

**Masalah yang dijawab.** Ulasan terlalu banyak untuk dibaca satu per satu, sehingga tim produk dan layanan sulit tahu *kapan* keluhan naik, *keluhan apa* yang paling meningkat, dan *ulasan mana* yang perlu ditangani lebih dulu.

**Cara kerjanya.**
1. **Ingesti:** CSV dibaca secara batch oleh Spark, lalu dibersihkan. Teks kosong dan teks sangat pendek dibuang. Teks ganda dibuang untuk data eksplorasi dan data model, sedangkan analisis tren tetap memakai seluruh ulasan sah.
2. **Penyimpanan:** data olahan disimpan sebagai Parquet yang dipartisi per tahun. Hasil agregat dan sampel ulasan disimpan di MongoDB Atlas.
3. **Pemrosesan:** Spark DataFrame untuk tren bulanan dan tema keluhan, serta RDD untuk memperlihatkan *lazy evaluation* dan *shuffle*.
4. **Pemodelan:** Spark MLlib (TF-IDF + Logistic Regression, dengan Naive Bayes sebagai pembanding) untuk mengenali ulasan negatif.
5. **Kinerja paralel:** percobaan jumlah partisi dan ukuran data pada 2 core.
6. **Basis keputusan:** dasbor dan rekomendasi yang terhubung langsung ke temuan.

**Temuan utama.**
- Porsi ulasan negatif naik dari 7,9–12,2% (2019–2021) menjadi sekitar 40% (2023–2024). Sebagian besar kenaikan terjadi karena jumlah ulasan turun tajam, jadi porsi harus dibaca bersama jumlah ulasan. November 2022 adalah pengecualian: kenaikannya nyata pada jumlah (4.421 ulasan negatif, porsi 50,1%).
- Tiga tema keluhan yang paling meningkat: Barang & penjual, Pengiriman & kurir, serta Promo & voucher.
- Model terbaik mencapai macro-F1 0,8777 pada data uji (ambang 0,35). Model bekerja baik pada ulasan panjang (recall negatif 88,2%) tetapi lemah pada ulasan 1–3 kata (31,2%), sehingga dipakai sebagai **alat triase, bukan penentu**.
- Penambahan partisi tidak mempercepat proses pada 2 core (speedup 0,78–1,08). Penyebab yang diduga: beban kerja singkat, biaya shuffle, dan hukum Amdahl.

**Rekomendasi.** Prioritaskan penelaahan tiga tema di atas, pakai aturan peringatan dini (waspada dan lonjakan), gunakan model hanya untuk triase, dan periksa rilis aplikasi sekitar November 2022.

**Kesesuaian dengan persyaratan teknis tugas.**

| Persyaratan | Yang dilakukan |
|---|---|
| Ingesti | Batch dari CSV, dengan alasan pemilihan |
| Penyimpanan | Parquet dipartisi per tahun dan MongoDB Atlas, dengan justifikasi model dokumen dan CAP |
| Pemrosesan | Spark DataFrame, plus RDD, lazy evaluation, dan shuffle |
| Analitik/ML | Pipeline MLlib dengan pembagian latih/validasi/uji, metrik macro-F1, precision, recall, dan analisis kesalahan |
| Kinerja paralel | Percobaan jumlah partisi (dengan dan tanpa cache) dan ukuran data (10%, 50%, 100%), dengan analisis penyebab |
| Etika dan privasi | Anonimisasi, telaah UU PDP, dan potensi bias |
| Basis keputusan | Dasbor dan rekomendasi keputusan |
| Repositori | README ini, versi lingkungan, dan riwayat commit seluruh anggota |

**Keterbatasan penting.** HDFS tidak dipakai (lingkungan satu mesin Colab), model dilatih pada sampel 20% data, kamus tema belum divalidasi manual, dan percobaan paralel hanya pada 2 core sehingga menunjukkan kecenderungan, bukan bukti kuat.

## 3. Pertanyaan analitik dan pengguna hasil

1. Kapan dan seberapa besar porsi ulasan negatif (bintang 1–2) berubah?
2. Tema keluhan apa yang paling meningkat?
3. Seberapa akurat model untuk mengenali ulasan negatif secara otomatis?

**Pengguna hasil:** tim produk dan layanan pelanggan. Hasilnya dipakai untuk menentukan prioritas perbaikan, peringatan dini kenaikan keluhan, dan triase ulasan.

## 4. Data

- Sumber: *E-Commerce Ratings and Reviews in Bahasa Indonesia* (Kaggle), ulasan Google Play 24 Agustus 2019 – 18 September 2024. Bahtiar, Dewa, & Luthfi (2023). https://doi.org/10.51519/journalisi.v5i3.539
- Tautan dataset: https://www.kaggle.com/datasets/satyaahb/ecommerce-ratings-and-reviews-in-bahasa-indonesia | Lisensi: Unknown
- Ukuran: 1.192.500 baris, 11 kolom, 428,5 MB. Data riil, tanpa pembesaran atau data sintetis.

**Alur data.**

| Tahap | Jumlah baris |
|---|---|
| Data mentah | 1.192.500 |
| Data valid, dipakai untuk tren bulanan (2 baris dibuang: teks, waktu, atau rating tidak valid) | 1.192.498 |
| Setelah teks ≤ 3 karakter atau tanpa huruf dibuang (69.487 dibuang) | 1.123.011 |
| Setelah teks ganda dibuang, data eksplorasi tiga kelas (464.865 dibuang) | 658.146 |
| Data biner (negatif vs positif), satu baris per teks unik | 627.291 (negatif 23,2%) |
| Sampel 20% untuk model | 125.902 (latih 100.644, uji 25.258) |

Untuk memilih ambang, data latih dibagi lagi menjadi 75.595 data latih dan 25.049 data validasi. Sekitar 42,7% ulasan memiliki teks yang persis sama dengan ulasan lain.

## 5. Arsitektur pipeline

```mermaid
flowchart LR
  A["CSV ulasan Google Play<br/>1,19 juta baris"] --> B["Spark: baca batch<br/>dan pembersihan"]
  B --> C[("Parquet<br/>dipartisi per tahun")]
  B --> D["Analisis Spark:<br/>tren, tema, RDD"]
  C --> E["MLlib: TF-IDF +<br/>Logistic Regression / Naive Bayes"]
  D --> F[("MongoDB Atlas<br/>tren_bulanan,<br/>ulasan_negatif_sampel")]
  E --> F
  F --> G["Dasbor dan<br/>rekomendasi keputusan"]
```

| Komponen | Pilihan | Alasan |
|---|---|---|
| Ingesti | Batch dari CSV | Data adalah arsip yang sudah lengkap, tidak ada aliran data waktu nyata |
| Penyimpanan data olahan | Parquet dipartisi per tahun (Google Drive) | Berkolom, terkompresi, dan Spark hanya membuka partisi yang diperlukan (partition pruning) |
| Penyimpanan NoSQL | MongoDB Atlas M0 (model dokumen) | Satu ulasan bisa memuat beberapa tema dalam satu larik; cenderung CP pada konfigurasi bawaan |
| Pemrosesan | Spark DataFrame dan RDD | Pembersihan, agregasi, dan demonstrasi lazy evaluation dan shuffle |
| Pemodelan | Spark MLlib | Pipeline TF-IDF + Logistic Regression, pembanding Naive Bayes |

MongoDB berisi dua koleksi: `tren_bulanan` (62 dokumen, satu per bulan) dan `ulasan_negatif_sampel` (2.000 dokumen dengan larik `tema`). HDFS tidak dipakai karena lingkungan hanya satu mesin Colab tanpa klaster HDFS.

## 6. Lingkungan dan versi

Google Colab (CPU, 2 core) · Python 3.13 · PySpark 4.2.1 (Spark 4.2.1) · Java OpenJDK 17 · pymongo · MongoDB Atlas M0 (replica set 3 node) · `SEED = 42`

## 7. Cara menjalankan ulang

1. Unduh dataset dari Kaggle dan simpan di Google Drive pada path
   `MyDrive/TUBES BIGDATA KELOMPOK 3/dataset/raw_review_googleplay.csv`.
2. Buka `notebooks/Final.ipynb` di Google Colab (runtime CPU biasa).
3. Siapkan MongoDB: buat cluster Atlas M0 gratis, buat user database, izinkan akses IP (`0.0.0.0/0` agar Colab bisa terhubung), lalu simpan string koneksi sebagai **Colab Secret** bernama `MONGODB_URI` dengan *Notebook access* aktif. 
4. Jalankan sel berurutan dari Sel 1 sampai Sel 26. Sel 1 memasang Java dan PySpark 4.2.1, Sel 2 meminta izin akses Drive.
5. Hasil olahan, tabel, dan gambar tersimpan di `MyDrive/mahadata_kelompok3/`.

Catatan: jumlah baris dan metrik model tetap karena memakai seed dan pembagian data yang disimpan. Waktu eksekusi, termasuk hasil percobaan paralel, berubah di setiap run. Sel 26 memeriksa angka kunci terhadap nilai acuan.

## 8. Hasil utama

**Tren.** Porsi ulasan negatif 12,0% (2019), 7,9% (2020), 12,2% (2021), 19,9% (2022), 40,2% (2023), 40,9% (2024). Sebagian besar kenaikan berasal dari volume ulasan yang turun tajam (pembagi mengecil), kecuali November 2022: porsi 50,1% dengan 4.421 ulasan negatif, sekitar 2,3 kali rata-rata tiga bulan sebelumnya. Sejak 2022-09 status waspada (porsi ≥ 25%) menyala 25 bulan berturut-turut.

![Tren bulanan](gambar/v1_tren_bulanan.png)

**Tema keluhan (2019–2021 → 2023–2024).** Barang & penjual 19,9% → 33,4%, Pengiriman & kurir 5,7% → 18,4%, Promo & voucher 9,1% → 19,2%. Tema dihitung dengan kamus kata kunci yang belum divalidasi manual.

![Tema keluhan](gambar/tema_keluhan.png)

**Model (data uji, 25.258 teks).**

| Model | Ambang | Macro-F1 | Precision negatif | Recall negatif |
|---|---|---|---|---|
| Pembanding: selalu tebak positif | – | 0,4344 | – | – |
| Logistic Regression | 0,50 | 0,8671 | 0,8560 | 0,7362 |
| Logistic Regression | 0,35 (dipilih di validasi) | 0,8777 | 0,8108 | 0,8138 |
| Naive Bayes | 0,55 (dipilih di validasi) | 0,8585 | 0,7118 | 0,8894 |

Recall negatif bergantung pada panjang ulasan: 31,2% (1–3 kata), 52,6% (4–7 kata), 73,6% (8–15 kata), 88,2% (lebih dari 15 kata). Model dipakai sebagai alat triase, bukan penentu.

![Recall menurut panjang ulasan](gambar/m10_recall_panjang.png)

**Kinerja paralel (2 core, rata-rata 3 ulangan).**

| Partisi | Tanpa cache: detik | Speedup | Dengan cache: detik | Speedup |
|---|---|---|---|---|
| 1 | 2,6 | 1,00 | 2,1 | 1,00 |
| 2 | 2,4 | 1,08 | 2,7 | 0,78 |
| 4 | 2,9 | 0,90 | 2,1 | 1,00 |
| 8 | 2,5 | 1,04 | 2,6 | 0,81 |

| Ukuran data | Baris | Waktu (detik) | Baris per detik |
|---|---|---|---|
| 10% | 62.654 | 0,20 | ±316 ribu |
| 50% | 313.911 | 0,76 | ±415 ribu |
| 100% | 627.291 | 1,55 | ±406 ribu |

Tidak ada percepatan berarti dari penambahan partisi. Penyebab yang diduga: hanya 2 core, beban kerja singkat sehingga biaya penjadwalan dan shuffle dominan, dan bagian yang tidak dapat diparalelkan (hukum Amdahl). Pada data 10 kali lebih besar, waktu naik sekitar 7,8 kali.

## 9. Dasbor dan rekomendasi

![Dasbor ringkas](gambar/dasbor_k1_k2.png)

Dasbor interaktif: [link]

1. **Prioritas perbaikan:** Barang & penjual, Pengiriman & kurir, serta Promo & voucher, lalu konfirmasi dengan membaca sampel ulasan.
2. **Peringatan dini:** aturan waspada (porsi ≥ 25%) dan lonjakan (naik ≥ 10 poin dari rata-rata tiga bulan sebelumnya, minimal 1.000 ulasan). Tampilkan jumlah ulasan berdampingan dengan porsi.
3. **Penggunaan model:** alat triase; ulasan pendek perlu tinjauan manual.
4. **Investigasi:** periksa rilis aplikasi sekitar November 2022 (versi 3.197 dan 3.196). Ini indikasi, belum bukti sebab-akibat.

## 10. Etika, privasi, dan UU PDP

- Kolom `userName` (99,83% berisi "Pengguna Google") dan `userImage` tidak dipakai di data olahan.
- URL, email, dan nomor telepon dihapus dengan regex. Contoh ulasan dipotong dan kata kasar disensor. Koleksi MongoDB tidak berisi nama pengguna.
- Prinsip minimisasi data, pembatasan tujuan (akademik), dan tidak ada upaya identifikasi ulang, sesuai UU No. 27 Tahun 2022 tentang Pelindungan Data Pribadi.
- Data mentah dan berkas Parquet tidak diunggah ke repositori. String koneksi MongoDB disimpan sebagai Colab Secret, bukan di kode.
- Bias: label diturunkan dari rating sehingga sebagian tidak sejalan dengan isi teks; kinerja model rendah pada ulasan pendek.

## 11. Keterbatasan

- Kelas netral (bintang 3) tidak dimodelkan; kamus tema belum divalidasi manual.
- Model dilatih pada sampel 20% (125.902 teks) dari 627.291 teks unik.
- Data 2019 (mulai 24 Agustus) dan 2024 (sampai 18 September) hanya sebagian tahun. Jumlah ulasan 2022–2024 juga jauh lebih sedikit dibanding 2020–2021, sehingga perbandingan antarperiode perlu hati-hati.
- Percobaan paralel hanya pada 2 core, 3 ulangan: menunjukkan kecenderungan, bukan bukti kuat.
- Keterangan versi aplikasi kosong pada sekitar 19% baris di periode Jun–Des 2022.
- HDFS tidak dipakai; penyimpanan memakai Parquet di Google Drive dan MongoDB Atlas.

## 12. Pernyataan penggunaan AI
Dalam proyek ini, kelompok menggunakan alat bantu generative AI (Claude) pada dua bagian. Pertama, penulisan dan perbaikan kode (PySpark, MLlib, dan MongoDB) di notebook. Kedua, bantuan menganalisis dan menafsirkan hasil, termasuk memeriksa kesesuaian angka di teks dengan output kode serta menyusun draf teks laporan. Semua kode dijalankan sendiri oleh kelompok di Google Colab, dan seluruh angka diambil dari hasil run tersebut. Keputusan analisis, pemilihan topik dan data, serta isi akhir laporan ditetapkan oleh kelompok.

## 13. Sitasi

Bahtiar, Dewa, & Luthfi (2023). https://doi.org/10.51519/journalisi.v5i3.539
