# Class Pelanggan
class Pelanggan:
    def __init__(self, id_pelanggan, nama, email):
        self.id_pelanggan = id_pelanggan
        self.nama = nama
        self.email = email

    def info(self):
        return (
            f"ID: {self.id_pelanggan} | "
            f"Nama: {self.nama} | "
            f"Email: {self.email}"
        )


# Dictionary untuk menyimpan objek pelanggan
daftar_pelanggan = {}


# Fungsi menambah pelanggan
def tambah_pelanggan(pelanggan):
    daftar_pelanggan[pelanggan.id_pelanggan] = pelanggan
    print("Pelanggan berhasil ditambahkan!")


# Fungsi menghapus pelanggan
def hapus_pelanggan(id_pelanggan):
    if id_pelanggan in daftar_pelanggan:
        del daftar_pelanggan[id_pelanggan]
        print("Pelanggan berhasil dihapus!")
    else:
        print("Pelanggan tidak ditemukan!")


# Fungsi mencari pelanggan
def cari_pelanggan(id_pelanggan):
    if id_pelanggan in daftar_pelanggan:
        print("Pelanggan ditemukan:")
        print(daftar_pelanggan[id_pelanggan].info())
    else:
        print("Pelanggan tidak ditemukan!")


# Menampilkan seluruh pelanggan
def tampilkan_pelanggan():
    print("\n=== DAFTAR PELANGGAN ===")

    if daftar_pelanggan:
        for pelanggan in daftar_pelanggan.values():
            print(pelanggan.info())
    else:
        print("Belum ada data pelanggan.")


# Membuat objek pelanggan
p1 = Pelanggan("P001", "Andi", "andi@gmail.com")
p2 = Pelanggan("P002", "Budi", "budi@gmail.com")
p3 = Pelanggan("P003", "Citra", "citra@gmail.com")

# Menambahkan pelanggan
tambah_pelanggan(p1)
tambah_pelanggan(p2)
tambah_pelanggan(p3)

# Menampilkan seluruh pelanggan
tampilkan_pelanggan()

# Mencari pelanggan
print("\n=== PENCARIAN PELANGGAN ===")
cari_pelanggan("P002")

# Menghapus pelanggan
print("\n=== HAPUS PELANGGAN ===")
hapus_pelanggan("P003")

# Menampilkan data setelah penghapusan
tampilkan_pelanggan()
