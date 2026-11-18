class Kendaraan:
    # Class attribute (dimiliki bersama oleh semua objek dari class ini)
    bahan_bakar = "Bensin"

    # Constructor untuk instance attributes
    def __init__(self, merk, warna, tahun):
        self.merk = merk
        self.warna = warna
        self.tahun = tahun

    def info_kendaraan(self):
        return f"Kendaraan {self.merk}, Warna: {self.warna}, Tahun: {self.tahun}"

# Instansiasi object
kendaraan1 = Kendaraan("Honda Vario 160", "Hitam", 2024)
kendaraan2 = Kendaraan("Toyota Avanza", "Putih", 2023)

# Demonstrasi Akses Instance Attribute (berbeda-beda tiap objek)
print("--- Akses Instance Attribute ---")
print(kendaraan1.info_kendaraan())
print(kendaraan2.info_kendaraan())

# Demonstrasi Akses Class Attribute (bisa diakses lewat class maupun objek)
print("\n--- Akses Class Attribute ---")
print(f"Akses melalui Class   : {Kendaraan.bahan_bakar}")
print(f"Akses melalui Objek 1 : {kendaraan1.bahan_bakar}")
print(f"Akses melalui Objek 2 : {kendaraan2.bahan_bakar}")