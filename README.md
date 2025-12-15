# Kode Wilayah Aceh 2022

[![Data](https://img.shields.io/badge/Data-CSV-green.svg)](data/)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Source](https://img.shields.io/badge/Source-Keputusan%20Gubernur%20Aceh-orange.svg)](#sumber-data)

Dataset lengkap kode dan data wilayah administrasi pemerintahan di Provinsi Aceh berdasarkan Keputusan Gubernur Aceh Nomor 140/1595/2022.

## 📊 Statistik Data

| Level | Jumlah | Dengan Keterangan |
|-------|-------:|------------------:|
| Kabupaten/Kota | 21 | 0 |
| Kecamatan | 202 | 8 |
| Mukim | 242 | 6 |
| Gampong | 5,492 | 269 |
| **Total** | **5,957** | **283** |

## 📁 Struktur Repository

```
kode-wilayah-aceh/
├── data/
│   ├── 01_kabupaten_kota.csv      # Data Kabupaten/Kota
│   ├── 02_kecamatan.csv           # Data Kecamatan
│   ├── 03_mukim.csv               # Data Mukim/Kemukiman
│   ├── 04_gampong.csv             # Data Gampong (Desa)
│   ├── 05_wilayah_aceh_combined.csv    # Semua level (flat)
│   └── 06_wilayah_aceh_hierarchy.csv   # Denormalized hierarchy
├── scripts/
│   └── extract_kode_wilayah.py    # Script ekstraksi data
├── docs/
│   ├── STRUKTUR_DATA.md           # Dokumentasi struktur data
│   └── SQL_EXAMPLES.md            # Contoh query SQL
├── README.md
└── LICENSE
```

## 🗂️ Format Kode Wilayah

```
11.XX.XX.XX.XXXX
│  │  │  │  └── Gampong (4 digit)
│  │  │  └───── Mukim (2 digit)
│  │  └──────── Kecamatan (2 digit)
│  └─────────── Kabupaten/Kota (2 digit)
└────────────── Provinsi (11 = Aceh)
```

## 📋 Daftar Kabupaten/Kota

| Kode | Nama | Kode | Nama |
|------|------|------|------|
| 11.01 | Aceh Selatan | 11.13 | Gayo Lues |
| 11.02 | Aceh Tenggara | 11.14 | Aceh Jaya |
| 11.03 | Aceh Timur | 11.15 | Nagan Raya |
| 11.04 | Aceh Tengah | 11.16 | Aceh Tamiang |
| 11.05 | Aceh Barat | 11.17 | Bener Meriah |
| 11.06 | Aceh Besar | 11.18 | Pidie Jaya |
| 11.07 | Pidie | 11.71 | Banda Aceh |
| 11.08 | Aceh Utara | 11.72 | Sabang |
| 11.09 | Simeulue | 11.73 | Lhokseumawe |
| 11.10 | Aceh Singkil | 11.74 | Langsa |
| 11.11 | Bireuen | 11.75 | Subulussalam |
| 11.12 | Aceh Barat Daya | | |

## 🚀 Quick Start

### Download Data

```bash
# Clone repository
git clone https://github.com/username/kode-wilayah-aceh.git

# Atau download file CSV langsung
wget https://raw.githubusercontent.com/username/kode-wilayah-aceh/main/data/04_gampong.csv
```

### Import ke Database

#### MySQL/MariaDB

```sql
-- Buat tabel
CREATE TABLE gampong (
    kode VARCHAR(16) PRIMARY KEY,
    nama VARCHAR(100) NOT NULL,
    keterangan TEXT,
    kode_mukim VARCHAR(11),
    kode_kecamatan VARCHAR(8),
    kode_kabupaten_kota VARCHAR(5)
);

-- Import data
LOAD DATA INFILE '/path/to/04_gampong.csv' 
INTO TABLE gampong 
FIELDS TERMINATED BY ',' 
ENCLOSED BY '"' 
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;
```

#### PostgreSQL

```sql
COPY gampong FROM '/path/to/04_gampong.csv' 
WITH (FORMAT csv, HEADER true);
```

#### Python/Pandas

```python
import pandas as pd

# Load data
gampong = pd.read_csv('data/04_gampong.csv')
kabkota = pd.read_csv('data/01_kabupaten_kota.csv')

# Filter by kabupaten
banda_aceh = gampong[gampong['kode_kabupaten_kota'] == '11.71']
print(f"Jumlah gampong di Banda Aceh: {len(banda_aceh)}")
```

## 📖 Dokumentasi

- [Struktur Data](docs/STRUKTUR_DATA.md) - Penjelasan detail setiap kolom
- [Contoh SQL](docs/SQL_EXAMPLES.md) - Query untuk berbagai kebutuhan

## 🔄 Menjalankan Script Ekstraksi

Jika ingin mengekstrak ulang dari file sumber:

```bash
cd scripts
python extract_kode_wilayah.py
```

**Requirement:** Python 3.6+

## 📝 Sumber Data

- **Dokumen**: Keputusan Gubernur Aceh Nomor 140/1595/2022
- **Tentang**: Penetapan Kode dan Data Wilayah Administrasi Pemerintahan di Aceh
- **Penerbit**: Biro Pemerintahan dan Otonomi Daerah Setda Aceh

## 📄 License

Dataset ini tersedia di bawah [MIT License](LICENSE). Data asli bersumber dari dokumen resmi pemerintah.

## 🤝 Kontribusi

Kontribusi sangat diterima! Silakan buka issue atau pull request jika menemukan kesalahan data atau ingin menambahkan fitur.

---

⭐ Jika repository ini bermanfaat, jangan lupa berikan star!
