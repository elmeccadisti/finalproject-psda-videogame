# 🎮 GAMEVERSE — Dashboard Analisis Penjualan Video Game

**Jelajahi Data. Temukan Game.**

GAMEVERSE merupakan dashboard interaktif untuk mengeksplorasi, menganalisis, dan memvisualisasikan data penjualan video game. Aplikasi ini dikembangkan menggunakan Python dan Streamlit dengan tampilan bertema retro arcade.

Project ini merupakan Final Project mata kuliah **Pemrograman dan Struktur Data untuk Analisis Data (PSDA)**. GAMEVERSE menggabungkan analisis data, struktur data, dan algoritma untuk memberikan pengalaman eksplorasi data penjualan video game yang interaktif dan informatif.

---

## 📌 Gambaran Umum Project

Industri video game memiliki pasar yang luas dengan berbagai genre, platform, publisher, dan wilayah penjualan. Data penjualan video game dapat memberikan informasi mengenai popularitas game, tren pasar, serta performa penjualan berdasarkan berbagai kategori.

GAMEVERSE mengolah data penjualan video game menjadi informasi yang lebih mudah dipahami melalui tiga halaman utama, yaitu **Overview, Game Collection, dan Game Explorer**.

Selain menyajikan visualisasi data, project ini juga menerapkan berbagai konsep struktur data dan algoritma, seperti Tree, Graph, Hashing, Searching, dan Sorting.

## 🎯 Tujuan Project

- Membangun dashboard interaktif untuk menganalisis data penjualan video game.
- Menampilkan visualisasi penjualan berdasarkan genre dan wilayah.
- Menerapkan algoritma pencarian dan pengurutan untuk eksplorasi data.
- Mengimplementasikan struktur data Tree untuk penelusuran game berdasarkan kategori.
- Mengimplementasikan struktur data Graph untuk rekomendasi game.
- Menerapkan Hashing untuk mendukung proses penyaringan data.
- Menyajikan hasil analisis melalui antarmuka yang informatif dan mudah digunakan.

---

## ✨ Fitur Utama

### 1. 📊 Overview

Halaman Overview menyajikan gambaran umum dataset dan informasi penting mengenai penjualan video game melalui statistik dan visualisasi interaktif.

Fitur yang tersedia:
- Menampilkan jumlah data game.
- Menampilkan total penjualan global.
- Menampilkan jumlah genre game.
- Menampilkan daftar game dengan penjualan tertinggi.
- Visualisasi distribusi penjualan berdasarkan genre.
- Visualisasi penjualan berdasarkan wilayah.

### 2. 🎮 Game Collection

Halaman Game Collection menampilkan koleksi video game dalam bentuk kartu interaktif yang dilengkapi gambar cover dan informasi game.

Fitur pencarian dan pengurutan diintegrasikan langsung ke dalam halaman ini sehingga pengguna dapat menjelajahi koleksi game dalam satu tempat.

Fitur yang tersedia:
- Menampilkan koleksi game beserta cover.
- Mencari game berdasarkan nama.
- Menyaring data berdasarkan kategori yang tersedia.
- Mengurutkan game berdasarkan kriteria tertentu.
- Melihat informasi detail game yang dipilih.
- Menampilkan rekomendasi game yang memiliki kemiripan.
- Menggunakan pagination untuk memudahkan penelusuran koleksi.

**Penerapan Searching dan Sorting:**

Algoritma Searching dan Sorting tidak disajikan sebagai halaman dashboard terpisah, melainkan menjadi bagian dari fitur Game Collection.

### 3. 🌳 Game Explorer

Halaman Game Explorer memungkinkan pengguna menjelajahi data video game menggunakan struktur data **Tree**.

Penelusuran dilakukan secara hierarkis berdasarkan tiga tingkatan:

**Genre → Platform → Publisher**

Fitur yang tersedia:
- Navigasi kategori game secara bertingkat.
- Menampilkan jumlah game pada setiap kategori.
- Menelusuri game berdasarkan kategori yang dipilih.
- Mengurutkan hasil berdasarkan penjualan global tertinggi.
- Menggunakan pagination untuk menampilkan hasil penelusuran.

---

## 🧠 Struktur Data dan Algoritma

Salah satu fokus utama pengembangan GAMEVERSE adalah penerapan struktur data dan algoritma dalam proses pengolahan serta eksplorasi data.

| Konsep | Algoritma / Struktur Data | Penerapan |
|---|---|---|
| Sorting | Quick Sort | Mengurutkan game berdasarkan penjualan global tertinggi. |
| Sorting | Merge Sort | Mengurutkan nama game dan tahun rilis. |
| Searching | Binary Search | Mencari nama game secara persis, berdasarkan awalan, dan berdasarkan peringkat. |
| Searching | Linear Search | Mencari kata yang terdapat di bagian tengah judul game. |
| Hashing | Hash Index | Mendukung penyaringan data berdasarkan Genre, Platform, dan Year. |
| Tree | Hierarchical Tree | Menelusuri game berdasarkan Genre, Platform, dan Publisher. |
| Graph | Game Recommendation Graph | Menemukan dan merekomendasikan game yang memiliki kemiripan. |

Penerapan tersebut menunjukkan bagaimana struktur data dan algoritma dapat digunakan untuk mendukung proses pengurutan, pencarian, penyaringan, pengorganisasian, serta rekomendasi data.

---

## 🛠️ Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama dalam pengembangan aplikasi. |
| Streamlit | Framework untuk membangun dashboard interaktif. |
| Pandas | Mengolah dan memanipulasi dataset. |
| Plotly | Membuat visualisasi data interaktif. |
| Requests | Mengirim permintaan HTTP untuk integrasi API. |
| HTML & CSS | Mengatur tampilan dan desain dashboard. |
| SteamGridDB API | Mengambil gambar cover video game. |
| Git & GitHub | Mengelola versi kode dan kolaborasi project. |

---

## 📂 Struktur Folder Project

Berikut merupakan struktur folder utama dalam repository GAMEVERSE:

```text
finalproject-psda-videogame/
│
├── app.py
├── cek_dataset.py
├── requirements.txt
├── README.md
│
├── assets/
│   ├── game_covers/
│   └── pixelvault_8bit_backsound.wav
│
├── components/
│   └── game-carousel/
│       └── index.html
│
├── dashboard/
│   ├── charts.py
│   ├── game_collection.py
│   ├── layout.py
│   ├── music_player.py
│   ├── overview.py
│   ├── sorting_searching.py
│   └── tree_explorer.py
│
├── data/
│   └── vgsales.csv
│
├── notebooks/
│   └── 01_data_preprocessing.ipynb
│
├── src/
│   ├── data_loader.py
│   ├── game_graph.py
│   ├── game_tree.py
│   ├── hashing_filter.py
│   ├── searching_name.py
│   ├── searching_rank.py
│   ├── searching_substring.py
│   ├── sorting_name.py
│   ├── sorting_sales.py
│   ├── sorting_year.py
│   └── steamgriddb.py
│
└── tests/
    ├── test_data_loader.py
    ├── test_game_tree.py
    ├── test_hashing_filter.py
    ├── test_searching_rank.py
    ├── test_searching_substring.py
    ├── test_sorting_sales.py
    └── test_sorting_year.py
```

### Penjelasan Folder

| Folder / File | Keterangan |
|---|---|
| `app.py` | File utama untuk menjalankan aplikasi Streamlit. |
| `dashboard/` | Berisi modul halaman dashboard, visualisasi, layout, dan komponen tampilan. |
| `src/` | Berisi implementasi struktur data, algoritma sorting, searching, hashing, dan rekomendasi game. |
| `data/` | Menyimpan dataset penjualan video game. |
| `assets/` | Menyimpan aset visual dan audio aplikasi. |
| `components/` | Menyimpan komponen antarmuka tambahan. |
| `notebooks/` | Menyimpan notebook untuk proses eksplorasi dan preprocessing data. |
| `tests/` | Menyimpan pengujian untuk fungsi dan algoritma yang dikembangkan. |

---

## 📊 Dataset

GAMEVERSE menggunakan dataset penjualan video game yang disimpan dalam file:

`data/vgsales.csv`

Dataset ini berisi **16.598 baris dan 11 kolom** yang memuat informasi mengenai nama game, platform, genre, publisher, tahun rilis, serta penjualan di berbagai wilayah.

Beberapa atribut utama dalam dataset:

| Atribut | Keterangan |
|---|---|
| Rank | Peringkat penjualan game. |
| Name | Nama video game. |
| Platform | Platform tempat game dirilis. |
| Year | Tahun rilis game. |
| Genre | Kategori atau genre game. |
| Publisher | Perusahaan penerbit game. |
| NA_Sales | Penjualan di wilayah Amerika Utara. |
| EU_Sales | Penjualan di wilayah Eropa. |
| JP_Sales | Penjualan di wilayah Jepang. |
| Other_Sales | Penjualan di wilayah lainnya. |
| Global_Sales | Total penjualan global. |

Nilai penjualan mengikuti satuan pada dataset asli, yaitu jutaan unit.

### Catatan Pengolahan Dataset

Beberapa kondisi dataset yang perlu diperhatikan:
- Kolom `Year` memiliki 271 nilai kosong.
- Kolom `Publisher` memiliki 58 nilai kosong.
- Terdapat 5.105 nama game duplikat karena satu game dapat dirilis pada beberapa platform.
- Kolom `Rank` memiliki nilai unik dan sudah terurut.

---

## 🚀 Instalasi dan Cara Menjalankan

Ikuti langkah-langkah berikut untuk menjalankan GAMEVERSE di komputer lokal.

### 1. Clone Repository

```bash
git clone https://github.com/elmeccadisti/finalproject-psda-videogame.git
```

### 2. Masuk ke Folder Project

```bash
cd finalproject-psda-videogame
```

### 3. Membuat Virtual Environment

```bash
python -m venv venv
```

Aktifkan virtual environment:

**Windows**

```bash
venv\Scripts\activate
```

**macOS / Linux**

```bash
source venv/bin/activate
```

### 4. Instalasi Dependencies

Jalankan perintah berikut:

```bash
pip install -r requirements.txt
```

### 5. Konfigurasi SteamGridDB API

GAMEVERSE menggunakan SteamGridDB untuk mengambil gambar cover video game.

Buat folder `.streamlit` pada direktori utama project, kemudian buat file `secrets.toml` di dalamnya.

Isi file tersebut dengan konfigurasi berikut:

```toml
STEAMGRIDDB_API_KEY = "masukkan_api_key_kamu"
```

Ganti `masukkan_api_key_kamu` dengan API key SteamGridDB milik pengguna.

Jika API key belum dikonfigurasi, aplikasi tetap dapat dijalankan, tetapi pengambilan cover game mungkin tidak tersedia.

### 6. Menjalankan Aplikasi

Jalankan perintah:

```bash
streamlit run app.py
```

Setelah aplikasi berjalan, buka alamat lokal yang ditampilkan pada terminal. Biasanya:

```text
http://localhost:8501
```

---

## 🧪 Pengujian

Project ini menyediakan folder `tests/` yang berisi pengujian untuk beberapa modul dan algoritma.

Untuk menjalankan pengujian, gunakan perintah:

```bash
python -m unittest discover -s tests
```

Pengujian ini membantu memastikan fungsi pengolahan data, struktur Tree, Hashing, Searching, dan Sorting berjalan sesuai implementasi yang diharapkan.

---

## 🎨 Desain Antarmuka

GAMEVERSE menggunakan konsep **Retro Arcade** yang terinspirasi dari tampilan permainan video klasik.

Karakteristik desain meliputi:
- Latar belakang gelap dengan aksen warna neon.
- Kombinasi warna cyan, ungu, pink, dan kuning.
- Tipografi bergaya pixel.
- Kartu game interaktif yang dilengkapi gambar cover.
- Navigasi bertema arcade.
- Pemutar musik latar untuk melengkapi pengalaman pengguna.

---

## 👥 Anggota Kelompok

Project GAMEVERSE dikembangkan secara berkelompok oleh lima orang anggota.

| No. | Nama Anggota | NRP | Tanggung Jawab |
|---|---|---|---|
| 1 | Elmecca Adisti Naula Mumtaz | 5052251001 | Pengembangan antarmuka, integrasi, pengujian, dan laporan.  |
| 2 | Anastasia Michelle Widjaja | 5052251004 | Implementasi quick sort, merge sort, dan tree. |
| 3 | Anindya Baskara Wibowo | 505251010 | Implementasi merge sort, binary search, dan edit video presentasi. |
| 4 | Aulia Nailatur Rahma | 5052251018 | Cleaning dataset, algoritma hashing, dan finishing tampilan.  |
| 5 | Daradjatun Nazat Aisyah | 5052251031 | Implementasi linear search substring dan graph similar games. |

---

## 🎓 Informasi Akademik

| Informasi | Keterangan |
|---|---|
| Nama Project | GAMEVERSE |
| Jenis Project | Final Project |
| Mata Kuliah | Pemrograman dan Struktur Data untuk Analisis Data (PSDA) |
| Topik | Dashboard Analisis Penjualan Video Game |
| Bahasa Pemrograman | Python |
| Framework | Streamlit |
| Jumlah Anggota | 5 orang |

---

## 🔗 Repository GitHub

Repository project dapat diakses melalui tautan berikut:

[GAMEVERSE — Dashboard Analisis Penjualan Video Game](https://github.com/elmeccadisti/finalproject-psda-videogame)

---

<p align="center">
  <b>🎮 GAMEVERSE</b>
  <br>
  <i>Jelajahi Data. Temukan Game.</i>
</p>
