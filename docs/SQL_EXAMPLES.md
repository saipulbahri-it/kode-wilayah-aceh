# Contoh Query SQL

Kumpulan query SQL untuk berbagai kebutuhan penggunaan data kode wilayah Aceh.

## Membuat Tabel

### MySQL / MariaDB

```sql
-- Tabel Kabupaten/Kota
CREATE TABLE kabupaten_kota (
    kode VARCHAR(5) PRIMARY KEY,
    nama VARCHAR(100) NOT NULL,
    keterangan TEXT,
    kode_provinsi VARCHAR(2) NOT NULL DEFAULT '11',
    INDEX idx_provinsi (kode_provinsi)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Tabel Kecamatan
CREATE TABLE kecamatan (
    kode VARCHAR(8) PRIMARY KEY,
    nama VARCHAR(100) NOT NULL,
    keterangan TEXT,
    kode_kabupaten_kota VARCHAR(5) NOT NULL,
    INDEX idx_kabkota (kode_kabupaten_kota),
    FOREIGN KEY (kode_kabupaten_kota) REFERENCES kabupaten_kota(kode)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Tabel Mukim
CREATE TABLE mukim (
    kode VARCHAR(11) PRIMARY KEY,
    nama VARCHAR(100) NOT NULL,
    keterangan TEXT,
    kode_kecamatan VARCHAR(8) NOT NULL,
    kode_kabupaten_kota VARCHAR(5) NOT NULL,
    INDEX idx_kecamatan (kode_kecamatan),
    INDEX idx_kabkota (kode_kabupaten_kota),
    FOREIGN KEY (kode_kecamatan) REFERENCES kecamatan(kode),
    FOREIGN KEY (kode_kabupaten_kota) REFERENCES kabupaten_kota(kode)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Tabel Gampong
CREATE TABLE gampong (
    kode VARCHAR(16) PRIMARY KEY,
    nama VARCHAR(100) NOT NULL,
    keterangan TEXT,
    kode_mukim VARCHAR(11) NOT NULL,
    kode_kecamatan VARCHAR(8) NOT NULL,
    kode_kabupaten_kota VARCHAR(5) NOT NULL,
    INDEX idx_mukim (kode_mukim),
    INDEX idx_kecamatan (kode_kecamatan),
    INDEX idx_kabkota (kode_kabupaten_kota),
    FOREIGN KEY (kode_mukim) REFERENCES mukim(kode),
    FOREIGN KEY (kode_kecamatan) REFERENCES kecamatan(kode),
    FOREIGN KEY (kode_kabupaten_kota) REFERENCES kabupaten_kota(kode)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
```

### PostgreSQL

```sql
-- Tabel Kabupaten/Kota
CREATE TABLE kabupaten_kota (
    kode VARCHAR(5) PRIMARY KEY,
    nama VARCHAR(100) NOT NULL,
    keterangan TEXT,
    kode_provinsi VARCHAR(2) NOT NULL DEFAULT '11'
);

-- Tabel Kecamatan
CREATE TABLE kecamatan (
    kode VARCHAR(8) PRIMARY KEY,
    nama VARCHAR(100) NOT NULL,
    keterangan TEXT,
    kode_kabupaten_kota VARCHAR(5) NOT NULL REFERENCES kabupaten_kota(kode)
);

-- Tabel Mukim
CREATE TABLE mukim (
    kode VARCHAR(11) PRIMARY KEY,
    nama VARCHAR(100) NOT NULL,
    keterangan TEXT,
    kode_kecamatan VARCHAR(8) NOT NULL REFERENCES kecamatan(kode),
    kode_kabupaten_kota VARCHAR(5) NOT NULL REFERENCES kabupaten_kota(kode)
);

-- Tabel Gampong
CREATE TABLE gampong (
    kode VARCHAR(16) PRIMARY KEY,
    nama VARCHAR(100) NOT NULL,
    keterangan TEXT,
    kode_mukim VARCHAR(11) NOT NULL REFERENCES mukim(kode),
    kode_kecamatan VARCHAR(8) NOT NULL REFERENCES kecamatan(kode),
    kode_kabupaten_kota VARCHAR(5) NOT NULL REFERENCES kabupaten_kota(kode)
);

-- Index
CREATE INDEX idx_kecamatan_kabkota ON kecamatan(kode_kabupaten_kota);
CREATE INDEX idx_mukim_kecamatan ON mukim(kode_kecamatan);
CREATE INDEX idx_gampong_mukim ON gampong(kode_mukim);
CREATE INDEX idx_gampong_kecamatan ON gampong(kode_kecamatan);
CREATE INDEX idx_gampong_kabkota ON gampong(kode_kabupaten_kota);
```

---

## Import Data

### MySQL

```sql
-- Import Kabupaten/Kota
LOAD DATA INFILE '/path/to/01_kabupaten_kota.csv' 
INTO TABLE kabupaten_kota 
FIELDS TERMINATED BY ',' 
ENCLOSED BY '"' 
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;

-- Import Kecamatan
LOAD DATA INFILE '/path/to/02_kecamatan.csv' 
INTO TABLE kecamatan 
FIELDS TERMINATED BY ',' 
ENCLOSED BY '"' 
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;

-- Import Mukim
LOAD DATA INFILE '/path/to/03_mukim.csv' 
INTO TABLE mukim 
FIELDS TERMINATED BY ',' 
ENCLOSED BY '"' 
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;

-- Import Gampong
LOAD DATA INFILE '/path/to/04_gampong.csv' 
INTO TABLE gampong 
FIELDS TERMINATED BY ',' 
ENCLOSED BY '"' 
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;
```

### PostgreSQL

```sql
COPY kabupaten_kota FROM '/path/to/01_kabupaten_kota.csv' WITH (FORMAT csv, HEADER true);
COPY kecamatan FROM '/path/to/02_kecamatan.csv' WITH (FORMAT csv, HEADER true);
COPY mukim FROM '/path/to/03_mukim.csv' WITH (FORMAT csv, HEADER true);
COPY gampong FROM '/path/to/04_gampong.csv' WITH (FORMAT csv, HEADER true);
```

---

## Query Umum

### Menghitung Jumlah Gampong per Kabupaten/Kota

```sql
SELECT 
    kk.kode,
    kk.nama AS kabupaten_kota,
    COUNT(g.kode) AS jumlah_gampong
FROM kabupaten_kota kk
LEFT JOIN gampong g ON g.kode_kabupaten_kota = kk.kode
GROUP BY kk.kode, kk.nama
ORDER BY jumlah_gampong DESC;
```

### Menghitung Statistik per Kabupaten/Kota

```sql
SELECT 
    kk.kode,
    kk.nama AS kabupaten_kota,
    COUNT(DISTINCT kc.kode) AS jumlah_kecamatan,
    COUNT(DISTINCT m.kode) AS jumlah_mukim,
    COUNT(DISTINCT g.kode) AS jumlah_gampong
FROM kabupaten_kota kk
LEFT JOIN kecamatan kc ON kc.kode_kabupaten_kota = kk.kode
LEFT JOIN mukim m ON m.kode_kabupaten_kota = kk.kode
LEFT JOIN gampong g ON g.kode_kabupaten_kota = kk.kode
GROUP BY kk.kode, kk.nama
ORDER BY kk.kode;
```

### Mencari Gampong Berdasarkan Nama

```sql
-- Pencarian exact
SELECT * FROM gampong WHERE nama = 'BANDA ACEH';

-- Pencarian partial (LIKE)
SELECT * FROM gampong WHERE nama LIKE '%MESJID%';

-- Pencarian case-insensitive
SELECT * FROM gampong WHERE LOWER(nama) LIKE LOWER('%banda%');
```

### Mendapatkan Hierarki Lengkap Suatu Gampong

```sql
SELECT 
    g.kode AS kode_gampong,
    g.nama AS nama_gampong,
    m.kode AS kode_mukim,
    m.nama AS nama_mukim,
    kc.kode AS kode_kecamatan,
    kc.nama AS nama_kecamatan,
    kk.kode AS kode_kabkota,
    kk.nama AS nama_kabkota
FROM gampong g
JOIN mukim m ON g.kode_mukim = m.kode
JOIN kecamatan kc ON g.kode_kecamatan = kc.kode
JOIN kabupaten_kota kk ON g.kode_kabupaten_kota = kk.kode
WHERE g.kode = '11.71.01.01.2001';
```

### Daftar Semua Gampong di Satu Kecamatan

```sql
SELECT 
    g.kode,
    g.nama,
    m.nama AS mukim,
    g.keterangan
FROM gampong g
JOIN mukim m ON g.kode_mukim = m.kode
WHERE g.kode_kecamatan = '11.71.01'
ORDER BY g.kode;
```

### Gampong dengan Keterangan (Perpindahan/Pemekaran)

```sql
SELECT 
    kode,
    nama,
    keterangan
FROM gampong 
WHERE keterangan IS NOT NULL 
  AND keterangan != ''
ORDER BY kode;
```

### Mencari Gampong yang Pindah Mukim

```sql
SELECT 
    kode,
    nama,
    keterangan
FROM gampong 
WHERE keterangan LIKE '%sebelumnya%'
   OR keterangan LIKE '%Semula%'
   OR keterangan LIKE '%perpindahan%'
ORDER BY kode;
```

---

## Query untuk Dropdown/Select

### Dropdown Kabupaten/Kota

```sql
SELECT kode, nama 
FROM kabupaten_kota 
ORDER BY nama;
```

### Dropdown Kecamatan (Filtered by Kabupaten)

```sql
SELECT kode, nama 
FROM kecamatan 
WHERE kode_kabupaten_kota = '11.71'  -- Banda Aceh
ORDER BY nama;
```

### Dropdown Mukim (Filtered by Kecamatan)

```sql
SELECT kode, nama 
FROM mukim 
WHERE kode_kecamatan = '11.71.01'
ORDER BY nama;
```

### Dropdown Gampong (Filtered by Mukim)

```sql
SELECT kode, nama 
FROM gampong 
WHERE kode_mukim = '11.71.01.01'
ORDER BY nama;
```

---

## Query untuk API/Autocomplete

### Search dengan Limit

```sql
SELECT kode, nama, 'gampong' AS level
FROM gampong 
WHERE nama LIKE '%MESJID%'
LIMIT 10;
```

### Search di Semua Level

```sql
SELECT kode, nama, 'kabupaten_kota' AS level FROM kabupaten_kota WHERE nama LIKE '%ACEH%'
UNION ALL
SELECT kode, nama, 'kecamatan' AS level FROM kecamatan WHERE nama LIKE '%ACEH%'
UNION ALL
SELECT kode, nama, 'mukim' AS level FROM mukim WHERE nama LIKE '%ACEH%'
UNION ALL
SELECT kode, nama, 'gampong' AS level FROM gampong WHERE nama LIKE '%ACEH%'
LIMIT 20;
```

---

## View untuk Kemudahan

### View Hierarki Lengkap

```sql
CREATE VIEW v_wilayah_hierarchy AS
SELECT 
    g.kode AS kode_gampong,
    g.nama AS nama_gampong,
    g.keterangan,
    m.kode AS kode_mukim,
    m.nama AS nama_mukim,
    kc.kode AS kode_kecamatan,
    kc.nama AS nama_kecamatan,
    kk.kode AS kode_kabkota,
    kk.nama AS nama_kabkota,
    '11' AS kode_provinsi,
    'ACEH' AS nama_provinsi
FROM gampong g
JOIN mukim m ON g.kode_mukim = m.kode
JOIN kecamatan kc ON g.kode_kecamatan = kc.kode
JOIN kabupaten_kota kk ON g.kode_kabupaten_kota = kk.kode;
```

### View Statistik

```sql
CREATE VIEW v_statistik_kabkota AS
SELECT 
    kk.kode,
    kk.nama,
    (SELECT COUNT(*) FROM kecamatan WHERE kode_kabupaten_kota = kk.kode) AS jml_kecamatan,
    (SELECT COUNT(*) FROM mukim WHERE kode_kabupaten_kota = kk.kode) AS jml_mukim,
    (SELECT COUNT(*) FROM gampong WHERE kode_kabupaten_kota = kk.kode) AS jml_gampong
FROM kabupaten_kota kk;
```
