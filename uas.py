import datetime

# Database sparepart tersedia (Dictionary)
katalog_sparepart = {
    "1": {"nama": "Kampas Rem", "harga": 45000},
    "2": {"nama": "Busi", "harga": 25000},
    "3": {"nama": "Ban Luar", "harga": 150000},
    "4": {"nama": "Filter Udara", "harga": 35000}
}

# --- Menghitung total biaya ---
def hitung_total(biaya_servis, biaya_part):
    return biaya_servis + biaya_part

# --- Menampilkan struk ---
def tampilkan_struk(nama, motor, keluhan, oli, parts_diganti, total):
    print("\n" + "="*40)
    print(f"{'STRUK SERVICE MOTOR':^40}")
    print("="*40)
    print(f"Tanggal  : {datetime.datetime.now().strftime('%d-%m-%Y %H:%M')}")
    print(f"Nama     : {nama}")
    print(f"Motor    : {motor.upper()}")
    print(f"Keluhan  : {keluhan}")
    print(f"Oli      : {oli}")
    print("-" * 40)
    print("Barang yang diganti:")
    
    if not parts_diganti:
        print("- (Tidak ada penggantian barang)")
    else:
        for p in parts_diganti:
            print(f"- {p['nama']:<20} : Rp {p['harga']:>10}")
            
    print("-" * 40)
    print(f"TOTAL BIAYA : Rp {total:>10}")
    print("="*40)
    print(f"{'Terima kasih telah service!':^40}")

def proses_service_motor():
    print("=== SISTEM SERVICE MOTOR DIGITAL ===")
    # 1. Input Data Dasar
    nama = input("Nama Pelanggan : ")
    jenis_motor = input("Jenis Motor (matic/manual/sport): ").lower()
    keluhan = input("Keluhan Motor : ")
    # 2. Proses Biaya Servis Dasar
    biaya_servis = 50000
    if "sport" in jenis_motor:
        biaya_servis += 30000
        print(">> Info: Biaya servis motor SPORT disesuaikan (+30rb).")
    # 3. Penggantian Barang/Sparepart (Perulangan)
    parts_diganti = []
    total_biaya_part = 0
    while True:
        tanya_part = input("\nAda penggantian barang/sparepart? (ya/tidak): ").lower()
        if tanya_part == "ya":
            print("\n--- KATALOG SPAREPART ---")
            for key, val in katalog_sparepart.items():
                print(f"{key}. {val['nama']} (Rp {val['harga']})")
            
            pilihan = input("Pilih nomor barang (atau '0' untuk selesai): ")
            
            if pilihan == '0':
                break
            elif pilihan in katalog_sparepart:
                barang = katalog_sparepart[pilihan]
                parts_diganti.append(barang)
                total_biaya_part += barang['harga']
                print(f" {barang['nama']} ditambahkan.")
            else:
                print(" Pilihan nomor tidak tersedia.")
        elif tanya_part == "tidak":
            break
        else:
            print(" Mohon ketik 'ya' atau 'tidak'.")

    # 4. Opsi Oli
    print("\n=== PILIHAN OLI ===")
    print("1. Biasa (+30.000)\n2. Sintetis (+50.000)\n3. Tidak ganti")
    pilih_oli = input("Pilih (1/2/3): ")
    
    oli_nama = "Tidak ganti"
    if pilih_oli == "1":
        oli_nama = "Oli Biasa"
        biaya_servis += 30000
    elif pilih_oli == "2":
        oli_nama = "Oli Sintetis"
        biaya_servis += 50000

    # 5. Hitung Total & Cetak Struk
    total_akhir = hitung_total(biaya_servis, total_biaya_part)
    tampilkan_struk(nama, jenis_motor, keluhan, oli_nama, parts_diganti, total_akhir)

# Menjalankan Program Utama
if __name__ == "__main__":
    proses_service_motor()