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
Proyek ini membangun *pipeline* pemrosesan data berskala besar (*end-to-end*) untuk menganalisis ±1,19 juta ulasan pengguna aplikasi Tokopedia (2019–2024). Pemrosesan terdistribusi, rekayasa fitur (TF-IDF), dan klasifikasi sentimen dijalankan menggunakan **Apache Spark (PySpark)**, hasil agregasi dan prediksi disimpan pada basis data NoSQL **MongoDB Atlas**, dan visualisasi interaktif disajikan melalui **Tableau**.
 
## 3. Latar belakang dan pertanyaan analitik

Ulasan pengguna di Google Play adalah sumber umpan balik yang besar, tetapi sulit dibaca satu per satu. Proyek ini menjawab tiga pertanyaan:

1. Kapan dan seberapa besar porsi ulasan negatif (bintang 1–2) berubah?
2. Tema keluhan apa yang paling meningkat?
3. Seberapa akurat model untuk mengenali ulasan negatif secara otomatis?

**Pengguna hasil:** tim produk dan layanan pelanggan. Hasilnya dipakai untuk menentukan prioritas perbaikan, peringatan dini kenaikan keluhan, dan triase ulasan.

## 4. Data

- Sumber: *E-Commerce Ratings and Reviews in Bahasa Indonesia* (Kaggle), ulasan Google Play 24 Agustus 2019 – 18 September 2024. Bahtiar, Dewa, & Luthfi (2023). https://doi.org/10.51519/journalisi.v5i3.539
- Tautan dataset: https://www.kaggle.com/datasets/satyaahb/ecommerce-ratings-and-reviews-in-bahasa-indonesia | Lisensi: Unknown
- Ukuran: 1.192.500 baris, 11 kolom, 428,5 MB. Data riil, tanpa pembesaran atau data sintetis.
  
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

HDFS tidak dipakai karena lingkungan hanya satu mesin Colab tanpa klaster HDFS.

## 6. Lingkungan dan versi

Google Colab (CPU, 2 core) · Python 3.13 · PySpark 4.2.1 (Spark 4.2.1) · Java OpenJDK 17 · pymongo · MongoDB Atlas M0 (replica set 3 node) · `SEED = 42`

## 7. Cara menjalankan ulang

1. Unduh dataset dari Kaggle dan simpan di Google Drive pada path
   `MyDrive/TUBES BIGDATA KELOMPOK 3/dataset/raw_review_googleplay.csv`.
2. Buka `notebooks/Final.ipynb` di Google Colab (runtime CPU biasa).
3. Siapkan MongoDB: buat cluster Atlas M0 gratis, buat user database, izinkan akses IP (`0.0.0.0/0` agar Colab bisa terhubung), lalu simpan string koneksi sebagai **Colab Secret** bernama `MONGODB_URI` dengan *Notebook access* aktif. **Jangan menulis string koneksi di notebook atau repositori.**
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

Dasbor: [link]

1. **Prioritas perbaikan:** Barang & penjual, Pengiriman & kurir, serta Promo & voucher, lalu konfirmasi dengan membaca sampel ulasan.
2. **Peringatan dini:** aturan waspada (porsi ≥ 25%) dan lonjakan (naik ≥ 10 poin dari rata-rata tiga bulan sebelumnya, minimal 1.000 ulasan). Tampilkan jumlah ulasan berdampingan dengan porsi.
3. **Penggunaan model:** alat triase; ulasan pendek perlu tinjauan manual.
4. **Investigasi:** periksa rilis aplikasi sekitar November 2022 (versi 3.197 dan 3.196). Ini indikasi, belum bukti sebab-akibat.

## 10. Etika, privasi, dan UU PDP

- Kolom `userName` (99,83% berisi "Pengguna Google") dan `userImage` tidak dipakai di data olahan.
- URL, email, dan nomor telepon dihapus dengan regex. Contoh ulasan dipotong dan kata kasar disensor. Koleksi MongoDB tidak berisi nama pengguna.
- Prinsip minimisasi data, pembatasan tujuan (akademik), dan tidak ada upaya identifikasi ulang, sesuai UU No. 27 Tahun 2022 tentang Pelindungan Data Pribadi.
- Bias: label diturunkan dari rating sehingga sebagian tidak sejalan dengan isi teks; kinerja model rendah pada ulasan pendek.

## 11. Keterbatasan

- Kelas netral (bintang 3) tidak dimodelkan; kamus tema belum divalidasi manual.
- Model dilatih pada sampel 20% (125.902 teks) dari 627.291 teks unik.
- Jumlah ulasan 2022–2024 jauh lebih sedikit dibanding 2020–2021 sehingga perbandingan antarperiode perlu hati-hati.
- Percobaan paralel hanya pada 2 core, 3 ulangan: menunjukkan kecenderungan, bukan bukti kuat.
- Keterangan versi aplikasi kosong pada sekitar 19% baris di periode Jun–Des 2022.

## 12. Pernyataan penggunaan AI
Dalam proyek ini, kelompok menggunakan alat bantu generative AI (Claude) pada dua bagian. Pertama, penulisan dan perbaikan kode (PySpark, MLlib, dan MongoDB) di notebook. Kedua, bantuan menganalisis dan menafsirkan hasil, termasuk memeriksa kesesuaian angka di teks dengan output kode serta menyusun draf teks laporan. Semua kode dijalankan sendiri oleh kelompok di Google Colab, dan seluruh angka diambil dari hasil run tersebut. Keputusan analisis, pemilihan topik dan data, serta isi akhir laporan ditetapkan oleh kelompok.

## 13. Sitasi

Bahtiar, Dewa, & Luthfi (2023). https://doi.org/10.51519/journalisi.v5i3.539
