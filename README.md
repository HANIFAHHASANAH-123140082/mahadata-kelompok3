# Analisis Sentimen dan Ekstraksi Topik Ulasan Aplikasi Tokopedia (2019–2024) Menggunakan Apache Spark dan MongoDB

Tugas Besar Mata Kuliah **Mahadata (IF25-40402)** — Program Studi Teknik Informatika, Institut Teknologi Sumatera (ITERA).

## 1. Ringkasan Proyek
Proyek ini membangun *pipeline* pemrosesan data berskala besar (*end-to-end*) untuk menganalisis ±1,19 juta ulasan pengguna aplikasi Tokopedia (2019–2024). Pemrosesan terdistribusi, rekayasa fitur (TF-IDF), dan klasifikasi sentimen dijalankan menggunakan **Apache Spark (PySpark)**, hasil agregasi dan prediksi disimpan pada basis data NoSQL **MongoDB Atlas**, dan visualisasi interaktif disajikan melalui **Tableau**.

## 2. Anggota Kelompok 3
| No | Nama Lengkap | NIM | Akun GitHub | Peran Utama |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Hanifah Hasanah | 123140082 | `@HANIFAHHASANAH-123140082` | Ingesti Data & Arsitektur Pipeline |
| 2 | Fanisa Aulia Safitri | *(isi NIM)* | `@applepi121` | Pemrosesan Teks, Pemodelan PySpark & Integrasi MongoDB |
| 3 | *(Nama Anggota 3)* | *(isi NIM)* | `@username` | Evaluasi Kinerja & Visualisasi Tableau |

## 3. Arsitektur Sistem & Struktur Repositori
Diagram arsitektur sistem tersimpan pada `docs/arsitektur_pipeline.png`.

```text
.
├── README.md           # Dokumentasi utama proyek
├── LICENSE             # Lisensi kode sumber (MIT License)
├── requirements.txt    # Daftar pustaka Python dan versinya
├── .gitignore          # Pengecualian berkas data besar dan kredensial
├── config/             # Templat konfigurasi tanpa kredensial (contoh.env)
├── data/               # Dokumentasi skema data dan sampel uji cepat
├── src/                # Kode sumber modular (ingesti, pemrosesan, pemodelan, evaluasi, nosql)
├── notebooks/          # Notebook eksplorasi yang telah dijalankan bersih
├── scripts/            # Skrip otomatisasi menjalankan ulang pipeline dan evaluasi
├── tests/              # Pengujian unit sederhana
├── results/            # Tabel metrik dan grafik hasil evaluasi
└── docs/               # Diagram arsitektur, slide presentasi, dan laporan akhir