# Bananettes – Data Analysis & Data Preparation

**Project:** Optimalisasi Produksi UMKM Bananettes  
**Team/Project ID:** A26-CS048  
**Role:** Data Science (DS)

## Overview

Bananettes merupakan UMKM yang menjual berbagai produk olahan pisang, seperti banana strudel, banana nugget, dan banana cake. Salah satu tantangan operasional yang dihadapi adalah menentukan jumlah produksi harian berdasarkan perkiraan. Kondisi tersebut dapat menyebabkan jumlah produk yang dibuat tidak sesuai dengan permintaan dan berujung pada sisa produksi (*waste*).

Proyek Data Science ini bertujuan untuk menganalisis data penjualan dan sisa produksi Bananettes selama Juni–Oktober 2026. Hasil analisis digunakan untuk memahami pola permintaan, mengidentifikasi produk dengan penjualan maupun *waste* tertentu, serta menyiapkan dataset bersih sebagai dasar pengembangan model prediksi permintaan harian oleh tim AI Engineer.

## Objectives

Analisis dalam notebook ini menjawab beberapa pertanyaan bisnis:

1. Produk apa yang paling banyak terjual dan memberikan kontribusi pendapatan terbesar selama Juni–Oktober 2026? Produk apa yang memiliki penjualan terendah?
2. Bagaimana tren penjualan dari bulan ke bulan dan bagaimana perbedaan permintaan antara *weekday* dan *weekend*?
3. Produk apa yang paling banyak mengalami sisa produksi (*waste*)?
4. Seberapa besar variasi permintaan harian pada produk-produk utama?

## Dataset

Notebook menggunakan dua dataset input:

| File | Deskripsi | Kolom utama |
|---|---|---|
| `bananettes_sales_juni_okt_2026.csv` | Catatan transaksi penjualan Juni–Oktober 2026 | `Tanggal`, `Orderan`, `Qty`, `Harga`, `Total`, `Sumber_Sheet` |
| `bananettes_waste_juni_okt_2026.csv` | Rekap sisa produksi per bulan | `Bulan`, `Produk`, `Total_Waste` |

Data penjualan awal terdiri dari 744 baris dan 6 kolom. Data *waste* terdiri dari 9 baris dan 3 kolom. Data *waste* tersedia dalam bentuk rekap bulanan, bukan catatan harian.

> **Catatan:** Kedua file CSV input harus tersedia di working directory notebook sebelum notebook dijalankan.

## Workflow

### 1. Data Gathering

Membaca dataset penjualan dan *waste* menggunakan Pandas.

### 2. Data Assessment

Memeriksa kualitas dan karakteristik data, meliputi:

- Struktur kolom dan tipe data.
- Missing values.
- Data duplikat.
- Inkonsistensi penulisan nama produk.
- Anomali perhitungan `Qty × Harga` terhadap `Total`.
- Format tanggal dan keterbatasan data *waste*.

### 3. Data Cleaning

Pembersihan data penjualan meliputi:

- Mengisi tanggal kosong menggunakan *forward fill* berdasarkan `Sumber_Sheet`.
- Mengonversi tanggal ke tipe `datetime`.
- Menyeragamkan nama produk dan memperbaiki sejumlah typo menggunakan mapping.
- Menghapus item `Extra Paperbag` karena bukan produk yang diproduksi dapur.
- Memisahkan pesanan menjadi kategori `Reguler` dan `Promo/Hampers`.
- Mengonversi kolom `Qty`, `Harga`, dan `Total` menjadi numerik.
- Mengisi harga kosong menggunakan median harga produk yang sama.
- Menghitung ulang `Total` berdasarkan `Qty × Harga`.
- Mengagregasikan data penjualan berdasarkan tanggal, nama produk, dan kategori pesanan.

Pembersihan data *waste* meliputi standardisasi nama bulan dan produk serta konversi jumlah *waste* menjadi numerik.

### 4. Exploratory Data Analysis (EDA)

EDA dilakukan untuk mengeksplorasi:

- Ringkasan jumlah produk terjual dan pendapatan per produk.
- Tren penjualan bulanan.
- Pola penjualan berdasarkan hari dalam seminggu.
- Perbandingan penjualan *weekday* dan *weekend*.
- Total dan persentase *waste* per produk.
- Variasi permintaan harian pada produk utama.

### 5. Visualization & Explanatory Analysis

Visualisasi menggunakan Matplotlib dan Seaborn untuk membantu memahami hasil analisis, antara lain:

- Top 10 produk berdasarkan jumlah terjual dan pendapatan.
- Tren penjualan bulanan.
- Rata-rata penjualan berdasarkan hari.
- Total *waste* dan *waste rate* per produk.
- Distribusi permintaan harian produk utama menggunakan boxplot.

### 6. Dataset Export

Notebook menghasilkan dua dataset bersih dalam format CSV:

| File output | Deskripsi |
|---|---|
| `bananettes_sales_daily_clean.csv` | Data penjualan yang telah dibersihkan dan diagregasikan per tanggal, produk, serta kategori pesanan |
| `bananettes_waste_bulanan_clean.csv` | Data *waste* bulanan yang telah dibersihkan dan distandardisasi |

Dataset hasil pembersihan dapat digunakan untuk analisis lanjutan dan menjadi salah satu sumber data bagi tim AI Engineer dalam pengembangan model forecasting.

## Key Findings

Berdasarkan hasil analisis pada periode Juni–Oktober 2026:

- **Produk utama:** Banana Strudel Choco Cheese mencatat 409 unit terjual dengan pendapatan sekitar Rp28,92 juta. Banana Strudel Choco mencatat 287 unit dengan pendapatan sekitar Rp17,39 juta.
- **Tren bulanan:** Penjualan turun dari 413 unit pada Juni menjadi 269 unit pada September, kemudian meningkat menjadi 493 unit pada Oktober.
- **Weekday vs. weekend:** Rata-rata penjualan harian pada weekend sebesar 15,82 unit, sedikit lebih tinggi dibandingkan weekday sebesar 14,12 unit.
- **Waste:** Total *waste* tercatat sebanyak 28 pcs dan terkonsentrasi pada tiga varian Banana Strudel. Jumlah tertinggi terdapat pada Banana Strudel Choco Cheese sebanyak 16 pcs.
- **Variasi permintaan:** Banana Strudel Choco Cheese dan Banana Strudel Choco memiliki variasi permintaan harian yang cukup lebar. Terdapat lonjakan penjualan hingga 21 dan 43 unit dalam sehari.
- **Pesanan borongan:** Banana Cake Pcs memiliki pola penjualan yang berbeda, yaitu 540 pcs dalam 8 hari aktif. Pola ini mengindikasikan pesanan borongan atau *pre-order*, sehingga perlu dipertimbangkan secara terpisah dari permintaan harian reguler.

## Tech Stack & Libraries

- **Python** – bahasa pemrograman untuk pengolahan dan analisis data.
- **Pandas** – manipulasi, pembersihan, dan agregasi data.
- **NumPy** – operasi numerik dan pengolahan data.
- **Matplotlib** – visualisasi data.
- **Seaborn** – visualisasi statistik.

## How to Run

### 1. Clone repository

```bash
git clone <repository-url>
cd <repository-folder>
```

### 2. Install dependencies

Pastikan Python sudah terpasang, kemudian jalankan:

```bash
pip install pandas numpy matplotlib seaborn
```

### 3. Prepare datasets

Letakkan kedua file CSV input pada working directory yang sama dengan notebook:

```text
project/
├── notebook_bananettes.ipynb
├── bananettes_sales_juni_okt_2026.csv
└── bananettes_waste_juni_okt_2026.csv
```

### 4. Run the notebook

Buka `notebook_bananettes.ipynb` menggunakan Jupyter Notebook, JupyterLab, atau Google Colab. Jalankan setiap cell secara berurutan.

### 5. Get the output

Setelah seluruh cell berhasil dijalankan, notebook akan menghasilkan:

```text
bananettes_sales_daily_clean.csv
bananettes_waste_bulanan_clean.csv
```

File output tersimpan di working directory tempat notebook dijalankan.

## Project Scope & Limitations

- Analisis menggunakan data penjualan periode Juni–Oktober 2026.
- Data *waste* hanya tersedia dalam rekap bulanan, sehingga analisisnya belum dapat dilakukan pada tingkat harian.
- Data produksi harian belum tersedia dalam dataset yang digunakan pada notebook ini.
- Pesanan promo, hampers, dan pesanan borongan memiliki karakteristik yang berbeda dari penjualan reguler dan perlu diperhatikan dalam analisis lanjutan.
- Notebook ini berfokus pada data preparation dan EDA. Pengembangan, evaluasi, serta pemilihan model forecasting dilakukan pada tahap terpisah oleh tim AI Engineer.

## Team

Project A26-CS048 – Optimalisasi Produksi UMKM Bananettes.

**Data Science (DS):** Data gathering, data assessment, data cleaning, exploratory data analysis, visualization, and clean dataset preparation.

---

*This notebook is part of the Bananettes project, which aims to support better production planning through sales data analysis and demand forecasting.*
