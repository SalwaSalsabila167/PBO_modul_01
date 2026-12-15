
class Buku:
    def __init__(self, judul, penulis, kode_buku, stok, lokasi_rak):
        # Atribut Public
        self.judul = judul
        self.penulis = penulis
        self.kode_buku = kode_buku

        # Atribut Protected
        self._stok = stok

        # Atribut Private
        self.__lokasi_rak = lokasi_rak

    # Getter lokasi rak
    def get_lokasi_rak(self):
        return self.__lokasi_rak

    # Setter lokasi rak
    def set_lokasi_rak(self, lokasi_baru):
        self.__lokasi_rak = lokasi_baru

    # Menambah stok buku
    def tambah_stok(self, jumlah):
        if jumlah > 0:
            self._stok += jumlah
        else:
            print("Jumlah stok harus lebih dari 0.")

    # Mengurangi stok buku
    def kurangi_stok(self, jumlah):
        if jumlah > 0 and self._stok >= jumlah:
            self._stok -= jumlah
            return True
        return False

    # Menampilkan informasi buku
    def tampilkan_info(self):
        print(f"Kode Buku  : {self.kode_buku}")
        print(f"Judul      : {self.judul}")
        print(f"Penulis    : {self.penulis}")
        print(f"Stok       : {self._stok}")
        print(f"Lokasi Rak : {self.get_lokasi_rak()}")


class Peminjaman:
    def __init__(self, buku, tanggal_pinjam, tanggal_kembali):
        self.kode_buku = buku.kode_buku
        self.tanggal_pinjam = tanggal_pinjam
        self.tanggal_kembali = tanggal_kembali
        self.status = "Dipinjam"

        # Association dengan objek 
        # Buku
        self.buku = buku

    # Menampilkan informasi peminjaman
    def info_peminjaman(self):
        print(f"Kode Buku       : {self.kode_buku}")
        print(f"Judul Buku      : {self.buku.judul}")
        print(f"Tanggal Pinjam  : {self.tanggal_pinjam}")
        print(f"Tanggal Kembali : {self.tanggal_kembali}")
        print(f"Status          : {self.status}")


class Anggota:
    def __init__(self, id_anggota, nama, maks_pinjam=2):
        # Atribut Public
        self.id_anggota = id_anggota
        self.nama = nama

        # Atribut Protected
        self._maks_pinjam = maks_pinjam

        # Atribut Private
        self.__status_aktif = True

        # Aggregation
        self.daftar_peminjaman = []

    # Getter status anggota
    def get_status(self):
        return self.__status_aktif

    # Setter status anggota
    def set_status(self, status_baru):
        self.__status_aktif = status_baru

    # Method meminjam buku
    def pinjam_buku(self, buku, tanggal_pinjam, tanggal_kembali):
        if not self.get_status():
            print(f"{self.nama} tidak dapat meminjam karena status tidak aktif.")
            return

        jumlah_dipinjam = sum(
            1 for p in self.daftar_peminjaman
            if p.status == "Dipinjam"
        )

        if jumlah_dipinjam >= self._maks_pinjam:
            print(f"{self.nama} sudah mencapai batas peminjaman.")
            return

        if buku.kurangi_stok(1):
            peminjaman = Peminjaman(
                buku, tanggal_pinjam, tanggal_kembali
            )
            self.daftar_peminjaman.append(peminjaman)
            print(f"{self.nama} berhasil meminjam {buku.judul}.")
        else:
            print(f"Stok buku {buku.judul} tidak tersedia.")

    # Method mengembalikan buku
    def kembalikan_buku(self, kode_buku):
        for peminjaman in self.daftar_peminjaman:
            if (peminjaman.kode_buku == kode_buku
                    and peminjaman.status == "Dipinjam"):
                peminjaman.status = "Dikembalikan"
                peminjaman.buku.tambah_stok(1)

                print(
                    f"{self.nama} berhasil mengembalikan "
                    f"{peminjaman.buku.judul}."
                )
                return

        print(f"Data peminjaman buku {kode_buku} tidak ditemukan.")

    # Menampilkan informasi anggota
    def tampilkan_info(self):
        print(f"ID Anggota  : {self.id_anggota}")
        print(f"Nama        : {self.nama}")
        print(f"Status      : {'Aktif' if self.get_status() else 'Tidak Aktif'}")
        print(f"Batas Pinjam: {self._maks_pinjam} buku")

    # Menampilkan daftar peminjaman
    def tampilkan_peminjaman(self):
        print(f"\nDaftar Peminjaman {self.nama}:")

        if not self.daftar_peminjaman:
            print("Belum ada peminjaman.")
        else:
            for peminjaman in self.daftar_peminjaman:
                peminjaman.info_peminjaman()
                print("-" * 35)


class Perpustakaan:
    def __init__(self, nama):
        self.nama = nama

        # Composition: perpustakaan mengelola objek Buku
        self.daftar_buku = []

    def tambah_buku(self, judul, penulis, kode_buku, stok, lokasi_rak):
        buku = Buku(judul, penulis, kode_buku, stok, lokasi_rak)
        self.daftar_buku.append(buku)
        return buku

    # Menampilkan seluruh buku
    def tampilkan_semua_buku(self):
        print(f"\nDaftar Buku {self.nama}:")

        for buku in self.daftar_buku:
            buku.tampilkan_info()
            print("-" * 35)


if __name__ == "__main__":

    # Membuat objek perpustakaan
    perpustakaan = Perpustakaan("Perpustakaan STITEK Bontang")

    # Membuat 3 objek buku
    buku1 = perpustakaan.tambah_buku(
        "Laskar Pelangi", "Andrea Hirata", "B001", 3, "Rak A1"
    )

    buku2 = perpustakaan.tambah_buku(
        "Bumi", "Tere Liye", "B002", 2, "Rak A2"
    )

    buku3 = perpustakaan.tambah_buku(
        "Negeri 5 Menara", "Ahmad Fuadi", "B003", 2, "Rak B1"
    )

    # Membuat 2 objek anggota
    anggota1 = Anggota("A001", "Salwa Salsabila")
    anggota2 = Anggota("A002", "Sarah Aulia")

    # Proses peminjaman
    print("=== PROSES PEMINJAMAN ===")

    anggota1.pinjam_buku(buku1, "27-11-2026", "04-12-2026")
    anggota1.pinjam_buku(buku2, "27-11-2026", "04-12-2026")
    anggota2.pinjam_buku(buku3, "27-11-2026", "04-12-2026")

    # Menampilkan informasi anggota
    print("\n=== INFORMASI ANGGOTA ===")

    anggota1.tampilkan_info()
    print()
    anggota2.tampilkan_info()

    # Menampilkan daftar peminjaman
    print("\n=== DAFTAR PEMINJAMAN ===")

    anggota1.tampilkan_peminjaman()
    anggota2.tampilkan_peminjaman()

    # Proses pengembalian buku
    print("\n=== PROSES PENGEMBALIAN ===")

    anggota1.kembalikan_buku("B001")
    anggota2.kembalikan_buku("B003")

    # Menampilkan data peminjaman setelah pengembalian
    print("\n=== DATA PEMINJAMAN SETELAH PENGEMBALIAN ===")

    anggota1.tampilkan_peminjaman()
    anggota2.tampilkan_peminjaman()

    # Menampilkan informasi buku dan stok terbaru
    print("\n=== INFORMASI BUKU DAN STOK TERBARU ===")

    perpustakaan.tampilkan_semua_buku()
