# Class Parent
class Karyawan:
    def __init__(self, nama, gaji_pokok):
        self.nama = nama
        self.gaji_pokok = gaji_pokok

    def info_gaji(self):
        return f"Nama: {self.nama}\nGaji Pokok: Rp{self.gaji_pokok:,}"


# Child Class Manager
class Manager(Karyawan):
    def __init__(self, nama, gaji_pokok, tunjangan):
        super().__init__(nama, gaji_pokok)
        self.tunjangan = tunjangan

    def info_gaji(self):
        total = self.gaji_pokok + self.tunjangan
        return (
            f"Nama: {self.nama} (Manager)\n"
            f"Gaji Pokok: Rp{self.gaji_pokok:,}\n"
            f"Tunjangan: Rp{self.tunjangan:,}\n"
            f"Total Gaji: Rp{total:,}"
        )


# Child Class Programmer
class Programmer(Karyawan):
    def __init__(self, nama, gaji_pokok, bonus):
        super().__init__(nama, gaji_pokok)
        self.bonus = bonus

    def info_gaji(self):
        total = self.gaji_pokok + self.bonus
        return (
            f"Nama: {self.nama} (Programmer)\n"
            f"Gaji Pokok: Rp{self.gaji_pokok:,}\n"
            f"Bonus: Rp{self.bonus:,}\n"
            f"Total Gaji: Rp{total:,}"
        )


# Class Departemen (Composition)
class Departemen:
    def __init__(self, nama_departemen):
        self.nama_departemen = nama_departemen
        self.daftar_karyawan = []

    def tambah_karyawan(self, karyawan):
        self.daftar_karyawan.append(karyawan)

    def tampilkan_karyawan(self):
        print(f"=== DEPARTEMEN {self.nama_departemen.upper()} ===")

        for karyawan in self.daftar_karyawan:
            print(karyawan.info_gaji())
            print("-" * 35)


# Instansiasi 2 Manager dan 2 Programmer
manager1 = Manager("Andi", 8000000, 2000000)
manager2 = Manager("Budi", 7500000, 1500000)

programmer1 = Programmer("Citra", 6000000, 1000000)
programmer2 = Programmer("Dina", 6500000, 1500000)


# Membuat objek Departemen
departemen = Departemen("Teknologi Informasi")

# Menambahkan karyawan ke departemen
departemen.tambah_karyawan(manager1)
departemen.tambah_karyawan(manager2)
departemen.tambah_karyawan(programmer1)
departemen.tambah_karyawan(programmer2)

# Menampilkan informasi gaji seluruh karyawan
departemen.tampilkan_karyawan()

