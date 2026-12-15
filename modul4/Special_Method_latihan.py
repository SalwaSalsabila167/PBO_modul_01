class Mahasiswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def __str__(self):
        return f"Mahasiswa: {self.nama} - Nilai: {self.nilai}"

    def __len__(self):
        return len(self.nama)

    def __eq__(self, other):
        return self.nilai == other.nilai

    def __add__(self, other):
        return self.nilai + other.nilai

    def __mul__(self, faktor):
        return self.nilai * faktor


# Membuat objek mahasiswa
m1 = Mahasiswa("Salwa Salsabila", 85)
m2 = Mahasiswa("Aulia", 85)
m3 = Mahasiswa("Rahma", 90)

# Representasi string
print("=== DATA MAHASISWA ===")
print(m1)
print(m2)
print(m3)

# Panjang nama
print("\nPanjang nama m1:", len(m1))

# Perbandingan nilai
print("\nApakah nilai m1 dan m2 sama?", m1 == m2)

# Operasi matematika
print("\nTotal nilai m1 + m2:", m1 + m2)
print("Nilai m1 x 2:", m1 * 2)

# Mengurutkan mahasiswa berdasarkan nilai
daftar_mahasiswa = [m1, m2, m3]
daftar_urut = sorted(
    daftar_mahasiswa,
    key=lambda x: x.nilai
)

print("\n=== URUTAN NILAI MAHASISWA ===")
for mahasiswa in daftar_urut:
    print(mahasiswa)
