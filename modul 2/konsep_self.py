
# Praktikum Modul 2
# Konsep Parameter Self

# Class MataKuliah
class MataKuliah:

    def __init__(self, kode, nama):
        self.kode = kode
        self.nama = nama
        self.mahasiswa = []

    # Method tambah mahasiswa
    def tambah_mahasiswa(self, mhs):
        self.mahasiswa.append(mhs)

    # Method daftar mahasiswa
    def daftar_mahasiswa(self):
        return [m.nama for m in self.mahasiswa]

    # Method jumlah mahasiswa
    def jumlah_mahasiswa(self):
        return len(self.mahasiswa)


# Class Mahasiswa
class Mahasiswa:

    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama


# Contoh penggunaan

# Membuat 2 objek MataKuliah
mk1 = MataKuliah("TI101", "Pemrograman Dasar")
mk2 = MataKuliah("TI102", "Struktur Data")


# Membuat 3 objek Mahasiswa
m1 = Mahasiswa("202512019", "Salwa Slasabila")
m2 = Mahasiswa("202512028", "Siti Fdillah")
m3 = Mahasiswa("202512018", "Mildawati")


# Mendaftarkan mahasiswa ke mata kuliah
mk1.tambah_mahasiswa(m1)
mk1.tambah_mahasiswa(m2)

mk2.tambah_mahasiswa(m2)
mk2.tambah_mahasiswa(m3)


# Menampilkan daftar dan jumlah mahasiswa
print("===== DATA MATA KULIAH =====")

print("\nMata Kuliah 1")
print("Kode:", mk1.kode)
print("Nama:", mk1.nama)
print("Daftar Mahasiswa:", mk1.daftar_mahasiswa())
print("Jumlah Mahasiswa:", mk1.jumlah_mahasiswa())

print("\nMata Kuliah 2")
print("Kode:", mk2.kode)
print("Nama:", mk2.nama)
print("Daftar Mahasiswa:", mk2.daftar_mahasiswa())
print("Jumlah Mahasiswa:", mk2.jumlah_mahasiswa())

