from abc import ABC, abstractmethod
import math

class Bentuk(ABC):
    @abstractmethod
    def luas(self):
        pass

    @abstractmethod
    def keliling(self):
        pass

class Lingkaran(Bentuk):
    def __init__(self, jari_jari):
        self.jari_jari = jari_jari

    def luas(self):
        return math.pi * (self.jari_jari ** 2)

    def keliling(self):
        return 2 * math.pi * self.jari_jari

class PersegiPanjang(Bentuk):
    def __init__(self, panjang, lebar, warna):
        self.panjang = panjang
        self.lebar = lebar
        self.warna = warna

    def luas(self):
        return self.panjang * self.lebar

    def keliling(self):
        return 2 * (self.panjang + self.lebar)

    def info(self):
        return f"Warna Persegi Panjang: {self.warna}"

# Class Persegi
class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi ** 2

    def keliling(self):
        return 4 * self.sisi

# Instansiasi objek
lingkaran = Lingkaran(5)
persegi_panjang = PersegiPanjang(4, 3, "Biru")
persegi = Persegi(5)


# Menampilkan hasil
print("=== INFORMASI BENTUK ===")

print("Luas Lingkaran:", round(lingkaran.luas(), 2))
print("Keliling Lingkaran:", round(lingkaran.keliling(), 2))

print("Luas Persegi Panjang:", persegi_panjang.luas())
print("Keliling Persegi Panjang:", persegi_panjang.keliling())
print(persegi_panjang.info())

print("Luas Persegi:", persegi.luas())
print("Keliling Persegi:", persegi.keliling())
