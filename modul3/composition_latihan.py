class Penulis:
    def __init__(self, nama):
        self.nama = nama


class Buku:
    def __init__(self, judul, penulis):
        self.judul = judul
        self.penulis = penulis  # Composition

    def info(self):
        return f"Buku: {self.judul}\nPenulis: {self.penulis.nama}"


# Instansiasi
penulis = Penulis("Salwa Salsabila")
buku = Buku("Belajar Pemrograman OOP", penulis)

print(buku.info())
