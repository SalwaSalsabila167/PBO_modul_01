class Mahasiswa:
    # Class attribute
    universitas = "STITEK Bontang"

    # Constructor dengan default parameter ipk=0.0
    def __init__(self, nama, nim, jurusan, ipk=0.0):
        self.nama = nama
        self.nim = nim
        self.jurusan = jurusan
        self.ipk = ipk

    def perkenalan_diri(self):
        return (
            f"Halo, saya {self.nama} (NIM: {self.nim}) dari jurusan {self.jurusan}, "
            f"mahasiswa {Mahasiswa.universitas}. IPK saat ini: {self.ipk:.2f}"
        )

    def update_ipk(self, ipk_baru):
        if 0.0 <= ipk_baru <= 4.0:
            self.ipk = ipk_baru
            return f"IPK {self.nama} berhasil diperbarui menjadi {self.ipk:.2f}"
        return "Gagal memperbarui IPK: Nilai harus berada di rentang 0.00 - 4.00."

    def predikat_kelulusan(self):
        if self.ipk >= 3.5:
            return "Cum Laude"
        elif self.ipk >= 3.0:
            return "Sangat Memuaskan"
        elif self.ipk >= 2.5:
            return "Memuaskan"
        elif self.ipk >= 2.0:
            return "Lulus"
        else:
            return "Belum Memenuhi Syarat Kelulusan"

# 4. Instansiasi 3 object mahasiswa dengan data berbeda
mhs1 = Mahasiswa("Salwa Salsabila", "202512019", "Teknik Informatika", 3.85)
mhs2 = Mahasiswa("Siti Fadillah Yulisa Putri", "202512028", "Teknik Informatika", 3.25)
mhs3 = Mahasiswa("Rafki Firdaus Alfandi Syam", "202512027", "Teknik Informatika") # Menggunakan default ipk=0.0

daftar_mahasiswa = [mhs1, mhs2, mhs3]

print(f"=== DEMONSTRASI TUGAS PRAKTIKUM: PBO {Mahasiswa.universitas.upper()} ===\n")

# Demonstrasi method perkenalan_diri() dan predikat_kelulusan()
for mhs in daftar_mahasiswa:
    print(mhs.perkenalan_diri())
    print(f"Predikat Kelulusan : {mhs.predikat_kelulusan()}\n")

# Demonstrasi method update_ipk() pada mhs3
print("--- Demonstrasi Update IPK ---")
print(mhs3.update_ipk(2.85))
print(f"Status terbaru {mhs3.nama} -> IPK: {mhs3.ipk:.2f}, Predikat: {mhs3.predikat_kelulusan()}")