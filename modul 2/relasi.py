
# Praktikum Modul 2
# Relasi Antar Class

# Class Nilai
class Nilai:
    def __init__(self, kode_mk: str, skor: float):
        self.kode_mk = kode_mk
        self.skor = skor


# Class Mahasiswa
class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama
        self.daftar_nilai = []  # Aggregation

    def tambah_nilai(self, nilai):
        self.daftar_nilai.append(nilai)

    # Method menghitung rata-rata
    def rata_rata(self):
        if not self.daftar_nilai:
            return 0

        total = sum(n.skor for n in self.daftar_nilai)
        return round(total / len(self.daftar_nilai), 2)


# Class MataKuliah
class MataKuliah:
    def __init__(self, kode: str, nama: str):
        self.kode = kode
        self.nama = nama


# Class ProgramStudi
class ProgramStudi:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_matakuliah = []  # Aggregation

    def tambah_matakuliah(self, mk: MataKuliah):
        self.daftar_matakuliah.append(mk)


# Class Universitas
class Universitas:
    def __init__(self, nama):
        self.nama = nama
        self.programs = []

    # Composition
    def buat_program(self, nama_prodi):
        prodi = ProgramStudi(nama_prodi)
        self.programs.append(prodi)
        return prodi


# Membuat objek Universitas
uni = Universitas("STITEK Bontang")

# Membuat 3 Program Studi
prodi_ti = uni.buat_program("Teknik Informatika")
prodi_si = uni.buat_program("Sistem Informasi")
prodi_mi = uni.buat_program("Manajemen Informatika")


# Menambahkan Mata Kuliah pada setiap Program Studi

# Teknik Informatika
mk1 = MataKuliah("TI101", "Pemrograman Dasar")
mk2 = MataKuliah("TI102", "Struktur Data")
prodi_ti.tambah_matakuliah(mk1)
prodi_ti.tambah_matakuliah(mk2)

# Sistem Informasi
mk3 = MataKuliah("SI101", "Analisis Sistem")
mk4 = MataKuliah("SI102", "Basis Data")
prodi_si.tambah_matakuliah(mk3)
prodi_si.tambah_matakuliah(mk4)

# Manajemen Informatika
mk5 = MataKuliah("MI101", "Pengantar Informatika")
mk6 = MataKuliah("MI102", "Sistem Informasi Manajemen")
prodi_mi.tambah_matakuliah(mk5)
prodi_mi.tambah_matakuliah(mk6)


# Membuat 3 objek Mahasiswa
m1 = Mahasiswa("202512019", "Salwa Salsabila")
m2 = Mahasiswa("202512018", "Mildawati")
m3 = Mahasiswa("202512017", "Budi")


# Menambahkan Nilai Mahasiswa


# Mahasiswa 1
m1.tambah_nilai(Nilai("TI101", 85))
m1.tambah_nilai(Nilai("TI102", 90))
m1.tambah_nilai(Nilai("SI101", 88))

# Mahasiswa 2
m2.tambah_nilai(Nilai("SI101", 90))
m2.tambah_nilai(Nilai("SI102", 85))
m2.tambah_nilai(Nilai("MI101", 80))

# Mahasiswa 3
m3.tambah_nilai(Nilai("MI101", 88))
m3.tambah_nilai(Nilai("MI102", 92))
m3.tambah_nilai(Nilai("TI101", 85))


# Menampilkan daftar Mata Kuliah setiap Program Studi
print("=" * 50)
print("DAFTAR PROGRAM STUDI DAN MATA KULIAH")
print("=" * 50)

for prodi in uni.programs:
    print(f"\nProgram Studi: {prodi.nama}")

    for mk in prodi.daftar_matakuliah:
        print(f"- {mk.kode}: {mk.nama}")


# Menampilkan daftar Nilai setiap Mahasiswa
semua_mahasiswa = [m1, m2, m3]

print("\n" + "=" * 50)
print("DAFTAR NILAI MAHASISWA")
print("=" * 50)

for m in semua_mahasiswa:
    print(f"\nNIM  : {m.nim}")
    print(f"Nama : {m.nama}")

    for n in m.daftar_nilai:
        print(f"- {n.kode_mk}: {n.skor}")


# Menampilkan rata-rata Nilai Mahasiswa
print("\n" + "=" * 50)
print("RATA-RATA NILAI MAHASISWA")
print("=" * 50)

for m in semua_mahasiswa:
    print(f"{m.nama}: {m.rata_rata()}")


# Fungsi report_program
def report_program(prodi: ProgramStudi,
                   semua_mahasiswa: list[Mahasiswa]):

    print(f"\nProgram Studi: {prodi.nama}")

    print(
        "Mata Kuliah:",
        ", ".join([mk.kode for mk in prodi.daftar_matakuliah]) or "-"
    )

    print("Mahasiswa dan rata-rata nilai:")

    for m in semua_mahasiswa:
        relevan = [
            n for n in m.daftar_nilai
            if any(
                n.kode_mk == mk.kode
                for mk in prodi.daftar_matakuliah
            )
        ]

        if relevan:
            avg = sum(n.skor for n in relevan) / len(relevan)
            print(f"    {m.nim} - {m.nama}: {round(avg, 2)}")

    print("-" * 50)


# Memanggil report_program untuk setiap Program Studi
print("\n" + "=" * 50)
print("LAPORAN SETIAP PROGRAM STUDI")
print("=" * 50)

for prodi in uni.programs:
    report_program(prodi, semua_mahasiswa)

