# Bananettes – Data Analysis & Data Preparation

**Project:** Optimalisasi Produksi UMKM Bananettes  
**Team/Project ID:** A26-CS048  
**Role:** Data Science (DS)  
**Live Dashboard:** [bananettes-analytics.streamlit.app](https://bananettes-analytics.streamlit.app/)

## Overview

Bananettes merupakan UMKM yang menjual berbagai produk olahan pisang, seperti banana strudel, banana nugget, dan banana cake. Salah satu tantangan operasional yang dihadapi adalah menentukan jumlah produksi harian berdasarkan perkiraan. Kondisi tersebut dapat menyebabkan jumlah produk yang dibuat tidak sesuai dengan permintaan dan berujung pada sisa produksi (*waste*).

Proyek Data Science ini bertujuan untuk menganalisis data penjualan dan sisa produksi Bananettes selama Juni–Oktober 2026. Hasil analisis digunakan untuk memahami pola permintaan, mengidentifikasi produk dengan penjualan maupun *waste* tertentu, serta menyiapkan dataset bersih sebagai dasar pengembangan model prediksi permintaan harian oleh tim AI Engineer.

## Objectives

Analisis dalam notebook ini menjawab beberapa pertanyaan bisnis:

1. Produk apa yang paling banyak terjual dan memberikan kontribusi pendapatan terbesar selama Juni–Oktober 2026? Produk apa yang memiliki penjualan terendah?
2. Bagaimana tren penjualan dari bulan ke bulan dan bagaimana perbedaan permintaan antara *weekday* dan *weekend*?
3. Produk apa yang paling banyak mengalami sisa produksi (*waste*)?
4. Seberapa besar variasi permintaan harian pada produk-produk utama?

## Repository Structure

```text
Data_Science/
├── Clean_doc/
│   ├── bananettes_data_dictionary.csv
│   ├── bananettes_sales_daily_clean.csv
│   ├── bananettes_sales_feature_engineered.csv
│   ├── bananettes_test.csv
│   ├── bananettes_train.csv
│   └── bananettes_waste_bulanan_clean.csv
├── Code/
│   ├── feature_engineering.ipynb
│   └── notebook_bananettes.ipynb
├── Doc/
│   ├── bananettes_sales_juni_okt_2026.csv
│   └── bananettes_waste_juni_okt_2026.csv
├── dashboard/
│   └── dashboard.py
├── template/
│   ├── template_penjualan_bananettes.csv
│   └── template_penjualan_bananettes.xlsx
├── README.md
└── requirements.txt
```

## Dataset

Dataset input mentah berada di folder `Doc/`:

| File | Deskripsi | Kolom utama |
|---|---|---|
| `Doc/bananettes_sales_juni_okt_2026.csv` | Catatan transaksi penjualan Juni–Oktober 2026 | `Tanggal`, `Orderan`, `Qty`, `Harga`, `Total`, `Sumber_Sheet` |
| `Doc/bananettes_waste_juni_okt_2026.csv` | Rekap sisa produksi per bulan | `Bulan`, `Produk`, `Total_Waste` |

Data penjualan awal terdiri dari 744 baris dan 6 kolom. Data *waste* terdiri dari 9 baris dan 3 kolom. Data *waste* tersedia dalam bentuk rekap bulanan, bukan catatan harian.

Folder `template/` juga menyediakan format standar pencatatan penjualan (`template_penjualan_bananettes.csv` dan `template_penjualan_bananettes.xlsx`) sebagai acuan pencatatan data ke depannya.

> **Catatan:** Pada kode notebook saat ini (`Code/notebook_bananettes.ipynb` dan `Code/feature_engineering.ipynb`), path pembacaan file masih diarahkan ke working directory notebook (sesuai penggunaan di Google Colab). Jika dijalankan secara lokal, sesuaikan path ke folder `../Doc/` atau `../Clean_doc/`, atau salin file input ke working directory notebook.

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

### 6. Feature Engineering & Data Splitting

Dilakukan pada `Code/feature_engineering.ipynb` menggunakan data penjualan harian yang telah dibersihkan (`bananettes_sales_daily_clean.csv`), meliputi:

- Pembuatan fitur waktu: `day_of_week`, `day_of_month`, `month`, dan `is_weekend`.
- Penambahan fitur kalender dan konteks lokal Bali: `is_national_holiday`, `is_bali_event`, `is_event`, `is_pre_galungan`, `is_pre_kuningan`, dan `is_bali_minor_event` beserta metadata nama event.
- Pembagian data latih dan uji menggunakan *time-based split* tanpa tanggal yang tumpang tindih.
- Penyusunan *data dictionary* yang mendokumentasikan tipe data, deskripsi, dan peran setiap kolom (`target`, `model feature`, `time identifier`, dan `metadata`).

### 7. Dataset Export

Seluruh hasil pembersihan dan *feature engineering* disimpan di folder `Clean_doc/`:

| File output | Deskripsi |
|---|---|
| `Clean_doc/bananettes_sales_daily_clean.csv` | Data penjualan yang telah dibersihkan dan diagregasikan per tanggal, produk, serta kategori pesanan |
| `Clean_doc/bananettes_waste_bulanan_clean.csv` | Data *waste* bulanan yang telah dibersihkan dan distandardisasi |
| `Clean_doc/bananettes_sales_feature_engineered.csv` | Dataset penjualan harian yang telah dilengkapi fitur waktu, hari libur, dan event Bali |
| `Clean_doc/bananettes_train.csv` | Data latih hasil *time-based split* untuk pengembangan model forecasting |
| `Clean_doc/bananettes_test.csv` | Data uji hasil *time-based split* untuk evaluasi model forecasting |
| `Clean_doc/bananettes_data_dictionary.csv` | Dokumentasi kolom, tipe data, deskripsi, dan peran fitur pada dataset |

Dataset hasil pembersihan dan *feature engineering* ini digunakan sebagai salah satu sumber data bagi tim AI Engineer dalam pengembangan model forecasting.

### 8. Interactive Dashboard

Dashboard EDA dibangun menggunakan Streamlit pada `dashboard/dashboard.py` dengan membaca dataset bersih dari folder `Clean_doc/`, dan dapat diakses secara online melalui [bananettes-analytics.streamlit.app](https://bananettes-analytics.streamlit.app/). Fitur utama yang tersedia meliputi:

- Filter interaktif berdasarkan rentang tanggal transaksi dan kategori pesanan (`Reguler`, `Promo/Hampers`, atau `Semua`).
- Ringkasan metrik KPI (total terjual, total pendapatan, jumlah hari aktif, dan total *waste*).
- Visualisasi keempat pertanyaan bisnis: produk terlaris dan terendah, tren bulanan serta perbandingan *weekday* vs. *weekend*, analisis *waste* dan *waste rate*, serta boxplot variasi permintaan harian 4 varian utama Banana Strudel.
- Ringkasan verifikasi cakupan 3 produk utama reguler yang dipetakan dengan model AI Engineer dan web app SPK.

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
- **openpyxl** – dukungan pembacaan/penulisan file Excel (`.xlsx`).
- **Streamlit** – pengembangan dashboard EDA interaktif.

## How to Run

### 1. Clone repository

```bash
git clone https://github.com/Asah-Capstone-Project/Data_Science.git
cd Data_Science
```

### 2. Install dependencies

Pastikan Python sudah terpasang, kemudian install seluruh dependency dari `requirements.txt`:

```bash
pip install -r requirements.txt
```

### 3. Menjalankan Notebook (Data Wrangling, EDA & Feature Engineering)

Buka notebook di folder `Code/` menggunakan Jupyter Notebook, JupyterLab, VS Code, atau Google Colab secara berurutan:

1. `Code/notebook_bananettes.ipynb` – proses *data wrangling*, EDA, dan pembuatan data bersih (`bananettes_sales_daily_clean.csv` dan `bananettes_waste_bulanan_clean.csv`).
2. `Code/feature_engineering.ipynb` – proses *feature engineering*, *time-based split*, dan pembuatan *data dictionary*.

> **Catatan:** Pastikan path input/output pada notebook disesuaikan dengan lokasi folder `Doc/` dan `Clean_doc/` apabila dijalankan di lingkungan lokal.

### 4. Menjalankan Dashboard Streamlit

Dari root folder repository, jalankan:

```bash
streamlit run dashboard/dashboard.py
```

Dashboard akan otomatis membaca dataset bersih dari folder `Clean_doc/` dan dapat diakses melalui browser pada alamat lokal yang ditampilkan Streamlit.

## Project Scope & Limitations

- Analisis menggunakan data penjualan periode Juni–Oktober 2026.
- Data *waste* hanya tersedia dalam rekap bulanan, sehingga analisisnya belum dapat dilakukan pada tingkat harian.
- Data produksi harian belum tersedia dalam dataset yang digunakan pada notebook ini.
- Pesanan promo, hampers, dan pesanan borongan memiliki karakteristik yang berbeda dari penjualan reguler dan perlu diperhatikan dalam analisis lanjutan.
- Repository ini berfokus pada *data preparation*, EDA, *feature engineering*, dan dashboard visualisasi. Pengembangan, evaluasi, serta pemilihan model forecasting dilakukan pada tahap terpisah oleh tim AI Engineer.

## Team

Project A26-CS048 – Optimalisasi Produksi UMKM Bananettes.

**Data Science (DS):** Data gathering, data assessment, data cleaning, exploratory data analysis, visualization, feature engineering, dataset preparation, and EDA dashboard.

---
