import re
import csv

def extract_nama_keterangan(text):
    """
    Memisahkan nama wilayah dan keterangan
    Returns: (nama, keterangan)
    """
    # Pattern untuk mendeteksi awal keterangan
    keterangan_patterns = [
        r'\s+(sebelumnya\s.+)$',
        r'\s+(Sebelumnya\s.+)$',
        r'\s+(semula\s.+)$',
        r'\s+(Semula\s.+)$',
        r'\s+(perpindahan\s.+)$',
        r'\s+(Perpindahan\s.+)$',
        r'\s+(Qanun\s.+)$',
        r'\s+(qanun\s.+)$',
        r'\s+(Hasil\s.+)$',
        r'\s+(Telah\s.+)$',
        r'\s+(Perubahan\s.+)$',
        r'\s+(Kep\.\s.+)$',
        r'\s+(UU\s.+)$',
        r'\s+(UUDRT\s.+)$',
        r'\s+(Gampong\sBaru\s.+)$',
        r'\s+(Mukim\sBaru\s.+)$',
        r'\s+(Kec\.\sBaru\s.+)$',
        r'\s+(Kecamatan\sBaru\s.+)$',
    ]
    
    nama = text.strip()
    keterangan = ''
    
    for pattern in keterangan_patterns:
        match = re.search(pattern, nama, re.IGNORECASE)
        if match:
            keterangan = match.group(1).strip()
            nama = nama[:match.start()].strip()
            break
    
    # Bersihkan nama dari trailing numbers yang berdiri sendiri
    nama = re.sub(r'\s+\d+$', '', nama)
    nama = nama.rstrip('.')
    nama = ' '.join(nama.split())
    
    return nama, keterangan


def parse_kode_wilayah(filepath):
    """
    Parse file kode wilayah Aceh dengan kolom keterangan terpisah
    """
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    lines = content.split('\n')
    
    kabupaten_kota = []
    kecamatan = []
    mukim = []
    gampong = []
    
    seen_kabkota = set()
    seen_kecamatan = set()
    seen_mukim = set()
    seen_gampong = set()
    
    kabkota_names = {
        '01': 'ACEH SELATAN',
        '02': 'ACEH TENGGARA', 
        '03': 'ACEH TIMUR',
        '04': 'ACEH TENGAH',
        '05': 'ACEH BARAT',
        '06': 'ACEH BESAR',
        '07': 'PIDIE',
        '08': 'ACEH UTARA',
        '09': 'SIMEULUE',
        '10': 'ACEH SINGKIL',
        '11': 'BIREUEN',
        '12': 'ACEH BARAT DAYA',
        '13': 'GAYO LUES',
        '14': 'ACEH JAYA',
        '15': 'NAGAN RAYA',
        '16': 'ACEH TAMIANG',
        '17': 'BENER MERIAH',
        '18': 'PIDIE JAYA',
        '71': 'BANDA ACEH',
        '72': 'SABANG',
        '73': 'LHOKSEUMAWE',
        '74': 'LANGSA',
        '75': 'SUBULUSSALAM'
    }
    
    for line in lines:
        line = line.strip()
        if not line or not line.startswith('11.'):
            continue
        
        # GAMPONG: 11.XX.XX.XX.YYYY
        m = re.match(r'^11\.(\d{2})\.(\d{2})\.(\d{2})\.(\d{4})\s+(\d+)\s+(.+)$', line)
        if m:
            kab_id, kec_id, muk_id, gamp_id = m.group(1), m.group(2), m.group(3), m.group(4)
            no_urut = m.group(5)
            raw_nama = m.group(6).strip()
            
            nama, keterangan = extract_nama_keterangan(raw_nama)
            kode = f"11.{kab_id}.{kec_id}.{muk_id}.{gamp_id}"
            
            if kode not in seen_gampong:
                seen_gampong.add(kode)
                gampong.append({
                    'kode': kode,
                    'nama': nama,
                    'keterangan': keterangan,
                    'kode_mukim': f"11.{kab_id}.{kec_id}.{muk_id}",
                    'kode_kecamatan': f"11.{kab_id}.{kec_id}",
                    'kode_kabkota': f"11.{kab_id}",
                })
            continue
        
        # MUKIM: 11.XX.XX.XX.
        m = re.match(r'^11\.(\d{2})\.(\d{2})\.(\d{2})\.+\s+(\d+)\s+(.+)$', line)
        if m:
            kab_id, kec_id, muk_id = m.group(1), m.group(2), m.group(3)
            no_urut = m.group(4)
            raw_nama = m.group(5).strip()
            
            nama, keterangan = extract_nama_keterangan(raw_nama)
            kode = f"11.{kab_id}.{kec_id}.{muk_id}"
            
            if kode not in seen_mukim:
                seen_mukim.add(kode)
                mukim.append({
                    'kode': kode,
                    'nama': nama,
                    'keterangan': keterangan,
                    'kode_kecamatan': f"11.{kab_id}.{kec_id}",
                    'kode_kabkota': f"11.{kab_id}",
                })
            continue
        
        # KECAMATAN Format 1: 11.XX.XX……
        m = re.match(r'^11\.(\d{2})\.(\d{2})[…\.]+\s+(\d+)\.\s+(.+)$', line)
        if m:
            kab_id, kec_id = m.group(1), m.group(2)
            no_urut = m.group(3)
            raw_nama = m.group(4).strip()
            
            nama, keterangan = extract_nama_keterangan(raw_nama)
            kode = f"11.{kab_id}.{kec_id}"
            
            if kode not in seen_kecamatan:
                seen_kecamatan.add(kode)
                kecamatan.append({
                    'kode': kode,
                    'nama': nama,
                    'keterangan': keterangan,
                    'kode_kabkota': f"11.{kab_id}",
                })
            continue
        
        # KECAMATAN Format 2: 11.XX.XX (tanpa titik)
        m = re.match(r'^11\.(\d{2})\.(\d{2})\s+(\d+)\.\s+(.+)$', line)
        if m:
            kab_id, kec_id = m.group(1), m.group(2)
            no_urut = m.group(3)
            raw_nama = m.group(4).strip()
            
            nama, keterangan = extract_nama_keterangan(raw_nama)
            kode = f"11.{kab_id}.{kec_id}"
            
            if kode not in seen_kecamatan:
                seen_kecamatan.add(kode)
                kecamatan.append({
                    'kode': kode,
                    'nama': nama,
                    'keterangan': keterangan,
                    'kode_kabkota': f"11.{kab_id}",
                })
            continue
        
        # KABUPATEN/KOTA
        m = re.match(r'^11\.(\d{2})[…\.]*\s+(\d+)\.\s+(.+)$', line)
        if m:
            kab_id = m.group(1)
            no_urut = m.group(2)
            raw_nama = m.group(3).strip()
            
            nama, keterangan = extract_nama_keterangan(raw_nama)
            kode = f"11.{kab_id}"
            
            if kode not in seen_kabkota:
                seen_kabkota.add(kode)
                std_nama = kabkota_names.get(kab_id, nama)
                kabupaten_kota.append({
                    'kode': kode,
                    'nama': std_nama,
                    'keterangan': keterangan,
                })
            continue
    
    return kabupaten_kota, kecamatan, mukim, gampong


def main():
    filepath = '/home/claude/kode_wilayah.pdf'
    
    print("="*70)
    print("   EKSTRAKSI DATA KODE WILAYAH ACEH (DENGAN KOLOM KETERANGAN)")
    print("   Sumber: Keputusan Gubernur Aceh No. 140/1595/2022")
    print("="*70)
    
    print("\n⏳ Parsing data kode wilayah...")
    kabupaten_kota, kecamatan, mukim, gampong = parse_kode_wilayah(filepath)
    
    # Sort
    kabupaten_kota.sort(key=lambda x: x['kode'])
    kecamatan.sort(key=lambda x: x['kode'])
    mukim.sort(key=lambda x: x['kode'])
    gampong.sort(key=lambda x: x['kode'])
    
    # Count records with keterangan
    kec_with_ket = sum(1 for x in kecamatan if x['keterangan'])
    muk_with_ket = sum(1 for x in mukim if x['keterangan'])
    gam_with_ket = sum(1 for x in gampong if x['keterangan'])
    
    print(f"\n📊 STATISTIK DATA:")
    print(f"   ┌──────────────────────────────────────────────────┐")
    print(f"   │ Level            │ Total  │ Dengan Keterangan   │")
    print(f"   ├──────────────────┼────────┼─────────────────────┤")
    print(f"   │ Kabupaten/Kota   │ {len(kabupaten_kota):>6} │ {0:>19} │")
    print(f"   │ Kecamatan        │ {len(kecamatan):>6} │ {kec_with_ket:>19} │")
    print(f"   │ Mukim            │ {len(mukim):>6} │ {muk_with_ket:>19} │")
    print(f"   │ Gampong          │ {len(gampong):>6} │ {gam_with_ket:>19} │")
    print(f"   ├──────────────────┼────────┼─────────────────────┤")
    total = len(kabupaten_kota) + len(kecamatan) + len(mukim) + len(gampong)
    total_ket = kec_with_ket + muk_with_ket + gam_with_ket
    print(f"   │ TOTAL            │ {total:>6} │ {total_ket:>19} │")
    print(f"   └──────────────────┴────────┴─────────────────────┘")
    
    print("\n📁 MENGEKSPOR FILE CSV...")
    
    output_dir = '/home/claude'
    
    # 1. Kabupaten/Kota
    with open(f'{output_dir}/01_kabupaten_kota.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['kode', 'nama', 'keterangan', 'kode_provinsi'])
        for item in kabupaten_kota:
            writer.writerow([item['kode'], item['nama'], item['keterangan'], '11'])
    print(f"   ✅ 01_kabupaten_kota.csv ({len(kabupaten_kota)} rows)")
    
    # 2. Kecamatan
    with open(f'{output_dir}/02_kecamatan.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['kode', 'nama', 'keterangan', 'kode_kabupaten_kota'])
        for item in kecamatan:
            writer.writerow([item['kode'], item['nama'], item['keterangan'], item['kode_kabkota']])
    print(f"   ✅ 02_kecamatan.csv ({len(kecamatan)} rows)")
    
    # 3. Mukim
    with open(f'{output_dir}/03_mukim.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['kode', 'nama', 'keterangan', 'kode_kecamatan', 'kode_kabupaten_kota'])
        for item in mukim:
            writer.writerow([
                item['kode'], 
                item['nama'], 
                item['keterangan'],
                item['kode_kecamatan'], 
                item['kode_kabkota']
            ])
    print(f"   ✅ 03_mukim.csv ({len(mukim)} rows)")
    
    # 4. Gampong
    with open(f'{output_dir}/04_gampong.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['kode', 'nama', 'keterangan', 'kode_mukim', 'kode_kecamatan', 'kode_kabupaten_kota'])
        for item in gampong:
            writer.writerow([
                item['kode'], 
                item['nama'],
                item['keterangan'],
                item['kode_mukim'],
                item['kode_kecamatan'], 
                item['kode_kabkota']
            ])
    print(f"   ✅ 04_gampong.csv ({len(gampong)} rows)")
    
    # 5. Combined
    with open(f'{output_dir}/05_wilayah_aceh_combined.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['kode', 'nama', 'keterangan', 'level', 'kode_parent', 'kode_provinsi'])
        
        for item in kabupaten_kota:
            writer.writerow([item['kode'], item['nama'], item['keterangan'], 'kabupaten_kota', '11', '11'])
        
        for item in kecamatan:
            writer.writerow([item['kode'], item['nama'], item['keterangan'], 'kecamatan', item['kode_kabkota'], '11'])
        
        for item in mukim:
            writer.writerow([item['kode'], item['nama'], item['keterangan'], 'mukim', item['kode_kecamatan'], '11'])
        
        for item in gampong:
            writer.writerow([item['kode'], item['nama'], item['keterangan'], 'gampong', item['kode_mukim'], '11'])
    print(f"   ✅ 05_wilayah_aceh_combined.csv ({total} rows)")
    
    # 6. Hierarchy (denormalized)
    kabkota_dict = {item['kode']: item['nama'] for item in kabupaten_kota}
    kecamatan_dict = {item['kode']: item['nama'] for item in kecamatan}
    mukim_dict = {item['kode']: item['nama'] for item in mukim}
    
    with open(f'{output_dir}/06_wilayah_aceh_hierarchy.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([
            'kode_gampong', 'nama_gampong', 'keterangan',
            'kode_mukim', 'nama_mukim',
            'kode_kecamatan', 'nama_kecamatan',
            'kode_kabkota', 'nama_kabkota',
            'kode_provinsi', 'nama_provinsi'
        ])
        
        for item in gampong:
            writer.writerow([
                item['kode'],
                item['nama'],
                item['keterangan'],
                item['kode_mukim'],
                mukim_dict.get(item['kode_mukim'], ''),
                item['kode_kecamatan'],
                kecamatan_dict.get(item['kode_kecamatan'], ''),
                item['kode_kabkota'],
                kabkota_dict.get(item['kode_kabkota'], ''),
                '11',
                'ACEH'
            ])
    print(f"   ✅ 06_wilayah_aceh_hierarchy.csv ({len(gampong)} rows)")
    
    print("\n" + "="*70)
    print("   ✅ EKSPOR SELESAI!")
    print("="*70)
    
    # Sample dengan keterangan
    print("\n📋 SAMPLE DATA DENGAN KETERANGAN:")
    print("-"*70)
    
    print("\n🏢 KECAMATAN DENGAN KETERANGAN:")
    count = 0
    for item in kecamatan:
        if item['keterangan'] and count < 3:
            print(f"   {item['kode']} │ {item['nama']}")
            print(f"            │ Ket: {item['keterangan']}")
            count += 1
    
    print("\n🏘️  MUKIM DENGAN KETERANGAN:")
    count = 0
    for item in mukim:
        if item['keterangan'] and count < 3:
            print(f"   {item['kode']} │ {item['nama']}")
            print(f"               │ Ket: {item['keterangan']}")
            count += 1
    
    print("\n🏠 GAMPONG DENGAN KETERANGAN:")
    count = 0
    for item in gampong:
        if item['keterangan'] and count < 5:
            print(f"   {item['kode']} │ {item['nama']}")
            print(f"                    │ Ket: {item['keterangan']}")
            count += 1


if __name__ == '__main__':
    main()
