class Dosen:
    def __init__(self, nama, nidn):
        self.nama = nama
        self.nidn = nidn

    def ajar_mata_kuliah(self, mata_kuliah):
        return f"Dosen {self.nama} (NIDN: {self.nidn}) sedang mengajar mata kuliah {mata_kuliah}."

# Instansiasi 2 object dosen
dosen1 = Dosen("Ir. Ahmad Fauzi, M.Kom.", "1105088901")
dosen2 = Dosen("Rina Marlina, S.Kom., M.T.", "1112049202")

# Memanggil method dan mencetak hasil
print(dosen1.ajar_mata_kuliah("Pemrograman Berorientasi Objek"))
print(dosen2.ajar_mata_kuliah("Sistem Basis Data"))