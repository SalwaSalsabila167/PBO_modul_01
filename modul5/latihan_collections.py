
# Class Buku
class Buku:
    def __init__(self, judul, penulis, tahun):
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun

    def info(self):
        return f"{self.judul} - {self.penulis} ({self.tahun})"


# List berisi 5 objek buku
daftar_buku = [
    Buku("Laskar Pelangi", "Andrea Hirata", 2005),
    Buku("Bumi", "Tere Liye", 2014),
    Buku("Negeri 5 Menara", "Ahmad Fuadi", 2009),
    Buku("Bulan", "Tere Liye", 2015),
    Buku("Sang Pemimpi", "Andrea Hirata", 2006)
]


# Fungsi mencari buku berdasarkan penulis
def cari_buku(penulis):
    hasil = []

    for buku in daftar_buku:
        if penulis.lower() in buku.penulis.lower():
            hasil.append(buku)

    return hasil


# Menampilkan hasil pencarian
print("=== PENCARIAN BUKU ===")

nama_penulis = "Tere Liye"
hasil_pencarian = cari_buku(nama_penulis)

print(f"Buku karya {nama_penulis}:")

if hasil_pencarian:
    for buku in hasil_pencarian:
        print(buku.info())
else:
    print("Buku tidak ditemukan.")
