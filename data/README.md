# Dokumentasi Dataset Ulasan Tokopedia (2019–2024)

## 1. Informasi Umum
- **Sumber Data:** Dataset Ulasan Aplikasi Tokopedia (Google Play Store, rentang tahun 2019–2024).
- **Tahun Akses:** 2026
- **Lisensi / Izin Penggunaan:** Digunakan khusus untuk keperluan akademik pada Tugas Besar Mata Kuliah Mahadata (IF25-40402), Institut Teknologi Sumatera.
- **Ukuran Dataset Mentah:** ±428,5 MB (±1,19 juta baris ulasan).
- **Data Sampel:** Tersedia pada `data/sample/tokopedia_sample.csv` untuk pengujian cepat *pipeline* tanpa mengunduh dataset penuh.

## 2. Skema Kolom
| Nama Kolom | Tipe Data | Deskripsi |
| :--- | :--- | :--- |
| `userName` | String | Nama pengguna pengulas (dianonimkan/tidak digunakan dalam pemodelan) |
| `score` | Integer | Skor penilaian bintang aplikasi (rentang 1–5) |
| `at` | Timestamp | Tanggal dan waktu ulasan dikirimkan |
| `content` | String | Teks isi ulasan pengguna |
| `thumbsUpCount` | Integer | Jumlah dukungan (*likes*) dari pengguna lain pada ulasan tersebut |
| `reviewCreatedVersion` | String | Versi aplikasi Tokopedia saat ulasan ditulis |

## 3. Tahapan Praproses Data
1. **Seleksi & Pembersihan Kolom:** Menghapus baris dengan nilai kosong (`null`) pada kolom `content` dan `score`.
2. **Normalisasi Teks (*Text Cleaning*):** Melakukan *case folding* (huruf kecil), menghapus karakter khusus/simbol non-alfanumerik, serta merapikan spasi berlebih.
3. **Penyaringan Panjang Teks:** Menghapus ulasan dengan panjang $\le 3$ karakter yang tidak mengandung informasi bermakna.
4. **Deduplikasi:** Menghapus entri ulasan duplikat berdasarkan isi teks dan waktu ulasan.
5. **Pelabelan Sentimen:** Mengonversi nilai `score` menjadi kelas sentimen: **Negatif** (`score` 1–2), **Netral** (`score` 3), dan **Positif** (`score` 4–5).