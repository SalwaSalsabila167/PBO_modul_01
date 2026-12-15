class Person:
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    def info(self):
        return f"Nama: {self.nama}, Umur: {self.umur} tahun"


class Mahasiswa(Person):
    def __init__(self, nama, umur, nim):
        super().__init__(nama, umur)
        self.nim = nim

    def info(self):
        return (
            f"Nama: {self.nama}\n"
            f"Umur: {self.umur} tahun\n"
            f"NIM: {self.nim}"
        )


# Instansiasi objek
mahasiswa1 = Mahasiswa(
    "Salwa Salsabila",
    19,
    "202512019"
)

# Menampilkan informasi mahasiswa
print("=== DATA MAHASISWA ===")
print(mahasiswa1.info())
