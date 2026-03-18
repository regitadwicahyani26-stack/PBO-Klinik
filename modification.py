class Pasien:
    def __init__(self, nama, layanan, biaya):
        self.nama = nama
        self.layanan = layanan
        self.biaya = biaya

    def __str__(self):
        return f"Pasien: {self.nama:15} | Layanan: {self.layanan:15} | Biaya: Rp{self.biaya:,}"


class Klinik:
    def __init__(self, nama_klinik):
        self.nama_klinik = nama_klinik
        self.daftar_antrian = []

    def tambah_pasien(self, objek_pasien):
        self.daftar_antrian.append(objek_pasien)
        print(f"{objek_pasien.nama} berhasil ditambahkan ke antrean.")

    def cari_pasien(self, nama):
        print(f"\nMencari pasien dengan nama: {nama}...")
        ketemu = False

        for p in self.daftar_antrian:
            if p.nama.lower() == nama.lower():
                print(f"✔ Pasien ditemukan! Detail: {p}")
                ketemu = True
                break

        if not ketemu:
            print(f"✖ Pasien atas nama '{nama}' tidak ditemukan dalam antrean.")

    def tampilkan_laporan(self):
        print(f"\n=== LAPORAN HARIAN {self.nama_klinik.upper()} ===")
        total_pendapatan = 0

        for p in self.daftar_antrian:
            print(p)
            total_pendapatan += p.biaya

        print("-" * 50)
        print(f"TOTAL PENDAPATAN HARI INI: Rp{total_pendapatan:,}")


# Program utama
klinik_kita = Klinik("Informatika Sehat")

p1 = Pasien("Alyas", "Cek Kesehatan Mental", 150000)
p2 = Pasien("Dimas", "Konsultasi Kejiwaan", 75000)
p3 = Pasien("Waye", "Cek Narkoba", 350000)

klinik_kita.tambah_pasien(p1)
klinik_kita.tambah_pasien(p2)
klinik_kita.tambah_pasien(p3)

klinik_kita.cari_pasien("Alyas")
klinik_kita.cari_pasien("Ridho")

klinik_kita.tampilkan_laporan()