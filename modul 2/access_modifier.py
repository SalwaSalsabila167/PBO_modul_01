
# Praktikum Modul 2
# Access Modifier: Public, Protected, Private

class Mahasiswa:

    def __init__(self, nim, nama, semester, ipk):
        self.nim = nim              # Public
        self.nama = nama            # Public
        self._semester = semester   # Protected
        self.__ipk = ipk            # Private

    # Getter Protected
    def get_semester(self):
        return self._semester

    # Setter Protected
    def set_semester(self, semester_baru):
        self._semester = semester_baru

    # Getter Private
    def get_ipk(self):
        return self.__ipk

    # Setter Private
    def set_ipk(self, ipk_baru):
        self.__ipk = ipk_baru


# Membuat 2 objek Mahasiswa
mhs1 = Mahasiswa("202512019", "Salwa Salsabila", 3, 3.75)
mhs2 = Mahasiswa("202512020", "Atika Arianti", 2, 3.40)


# Menampilkan Data Awal Mahasiswa
print("===== DATA AWAL MAHASISWA =====")

print("\nMahasiswa 1")
print("NIM      :", mhs1.nim)
print("Nama     :", mhs1.nama)
print("Semester :", mhs1.get_semester())
print("IPK      :", mhs1.get_ipk())

print("\nMahasiswa 2")
print("NIM      :", mhs2.nim)
print("Nama     :", mhs2.nama)
print("Semester :", mhs2.get_semester())
print("IPK      :", mhs2.get_ipk())


# Mengubah Semester dan IPK
mhs1.set_semester(4)
mhs1.set_ipk(3.85)

mhs2.set_semester(3)
mhs2.set_ipk(3.65)


# Menampilkan Data Setelah Perubahan
print("\n===== DATA SETELAH DIUBAH =====")

print("\nMahasiswa 1")
print("NIM      :", mhs1.nim)
print("Nama     :", mhs1.nama)
print("Semester :", mhs1.get_semester())
print("IPK      :", mhs1.get_ipk())

print("\nMahasiswa 2")
print("NIM      :", mhs2.nim)
print("Nama     :", mhs2.nama)
print("Semester :", mhs2.get_semester())
print("IPK      :", mhs2.get_ipk())

