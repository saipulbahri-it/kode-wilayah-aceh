# Struktur Data Kode Wilayah Aceh

## Overview

Dataset ini berisi data wilayah administrasi pemerintahan di Provinsi Aceh dengan 4 level hierarki:
1. **Kabupaten/Kota** - Level tertinggi di bawah provinsi
2. **Kecamatan** - Wilayah di bawah kabupaten/kota
3. **Mukim/Kemukiman** - Wilayah adat khas Aceh di bawah kecamatan
4. **Gampong** - Setara dengan desa, unit terkecil

## File Data

### 1. `01_kabupaten_kota.csv`

Data 21 Kabupaten dan 5 Kota di Provinsi Aceh.

| Kolom | Tipe Data | Deskripsi | Contoh |
|-------|-----------|-----------|--------|
| `kode` | VARCHAR(5) | Kode wilayah unik | `11.01` |
| `nama` | VARCHAR(100) | Nama kabupaten/kota | `ACEH SELATAN` |
| `keterangan` | TEXT | Catatan/referensi regulasi | _(biasanya kosong)_ |
| `kode_provinsi` | VARCHAR(2) | Kode provinsi induk | `11` |

**Primary Key:** `kode`

---

### 2. `02_kecamatan.csv`

Data 202 Kecamatan di Provinsi Aceh.

| Kolom | Tipe Data | Deskripsi | Contoh |
|-------|-----------|-----------|--------|
| `kode` | VARCHAR(8) | Kode wilayah unik | `11.01.01` |
| `nama` | VARCHAR(100) | Nama kecamatan | `BAKONGAN` |
| `keterangan` | TEXT | Catatan/referensi regulasi | `Qanun Kab. Aceh Besar No.10 Thn 2000` |
| `kode_kabupaten_kota` | VARCHAR(5) | FK ke kabupaten/kota | `11.01` |

**Primary Key:** `kode`  
**Foreign Key:** `kode_kabupaten_kota` → `01_kabupaten_kota.kode`

---

### 3. `03_mukim.csv`

Data 242 Mukim/Kemukiman di Provinsi Aceh.

| Kolom | Tipe Data | Deskripsi | Contoh |
|-------|-----------|-----------|--------|
| `kode` | VARCHAR(11) | Kode wilayah unik | `11.01.01.01` |
| `nama` | VARCHAR(100) | Nama mukim | `KEUDE BAKONGAN` |
| `keterangan` | TEXT | Catatan (perpindahan, Qanun, dll) | `Semula berada di Kec. Simeulue Timur` |
| `kode_kecamatan` | VARCHAR(8) | FK ke kecamatan | `11.01.01` |
| `kode_kabupaten_kota` | VARCHAR(5) | FK ke kabupaten/kota | `11.01` |

**Primary Key:** `kode`  
**Foreign Key:** 
- `kode_kecamatan` → `02_kecamatan.kode`
- `kode_kabupaten_kota` → `01_kabupaten_kota.kode`

---

### 4. `04_gampong.csv`

Data 5,492 Gampong (Desa) di Provinsi Aceh.

| Kolom | Tipe Data | Deskripsi | Contoh |
|-------|-----------|-----------|--------|
| `kode` | VARCHAR(16) | Kode wilayah unik | `11.01.01.01.2001` |
| `nama` | VARCHAR(100) | Nama gampong | `KEUDE BAKONGAN` |
| `keterangan` | TEXT | Catatan (perpindahan mukim, Qanun, dll) | `sebelumnya di Kemukiman Ujong Padang` |
| `kode_mukim` | VARCHAR(11) | FK ke mukim | `11.01.01.01` |
| `kode_kecamatan` | VARCHAR(8) | FK ke kecamatan | `11.01.01` |
| `kode_kabupaten_kota` | VARCHAR(5) | FK ke kabupaten/kota | `11.01` |

**Primary Key:** `kode`  
**Foreign Key:** 
- `kode_mukim` → `03_mukim.kode`
- `kode_kecamatan` → `02_kecamatan.kode`
- `kode_kabupaten_kota` → `01_kabupaten_kota.kode`

---

### 5. `05_wilayah_aceh_combined.csv`

Data gabungan semua level dalam satu tabel flat. Cocok untuk single-table database design.

| Kolom | Tipe Data | Deskripsi | Contoh |
|-------|-----------|-----------|--------|
| `kode` | VARCHAR(16) | Kode wilayah unik | `11.01.01.01.2001` |
| `nama` | VARCHAR(100) | Nama wilayah | `KEUDE BAKONGAN` |
| `keterangan` | TEXT | Catatan/keterangan | |
| `level` | VARCHAR(20) | Level wilayah | `gampong` |
| `kode_parent` | VARCHAR(11) | Kode wilayah parent | `11.01.01.01` |
| `kode_provinsi` | VARCHAR(2) | Kode provinsi | `11` |

**Primary Key:** `kode`

**Level Values:**
- `kabupaten_kota`
- `kecamatan`
- `mukim`
- `gampong`

---

### 6. `06_wilayah_aceh_hierarchy.csv`

Data denormalized dengan hierarki lengkap. Cocok untuk reporting dan analisis.

| Kolom | Tipe Data | Deskripsi |
|-------|-----------|-----------|
| `kode_gampong` | VARCHAR(16) | Kode gampong |
| `nama_gampong` | VARCHAR(100) | Nama gampong |
| `keterangan` | TEXT | Keterangan gampong |
| `kode_mukim` | VARCHAR(11) | Kode mukim |
| `nama_mukim` | VARCHAR(100) | Nama mukim |
| `kode_kecamatan` | VARCHAR(8) | Kode kecamatan |
| `nama_kecamatan` | VARCHAR(100) | Nama kecamatan |
| `kode_kabkota` | VARCHAR(5) | Kode kabupaten/kota |
| `nama_kabkota` | VARCHAR(100) | Nama kabupaten/kota |
| `kode_provinsi` | VARCHAR(2) | Kode provinsi |
| `nama_provinsi` | VARCHAR(50) | Nama provinsi |

---

## Kolom Keterangan

Kolom `keterangan` berisi informasi tambahan tentang wilayah, seperti:

| Jenis Keterangan | Contoh |
|------------------|--------|
| Perpindahan wilayah | `sebelumnya di Kemukiman Ujong Padang` |
| Referensi Qanun | `Qanun Kab. Aceh Besar No.10 Thn 2000` |
| Pemekaran | `Hasil pemekaran dari Gampong Seulalah` |
| Perubahan nama | `Perubahan Nama gampong BTN menjadi Serambi Indah` |
| Referensi UU | `UUDRT No. 7 Tahun 1956` |

---

## Entity Relationship Diagram

```
┌─────────────────┐
│ PROVINSI (11)   │
└────────┬────────┘
         │ 1:N
         ▼
┌─────────────────┐
│ KABUPATEN/KOTA  │
│ (21 records)    │
└────────┬────────┘
         │ 1:N
         ▼
┌─────────────────┐
│ KECAMATAN       │
│ (202 records)   │
└────────┬────────┘
         │ 1:N
         ▼
┌─────────────────┐
│ MUKIM           │
│ (242 records)   │
└────────┬────────┘
         │ 1:N
         ▼
┌─────────────────┐
│ GAMPONG         │
│ (5,492 records) │
└─────────────────┘
```

---

## Encoding dan Format

- **Encoding:** UTF-8
- **Line Ending:** CRLF (Windows compatible)
- **Delimiter:** Koma (`,`)
- **Quote Character:** Double quote (`"`)
- **Header:** Baris pertama adalah header kolom
