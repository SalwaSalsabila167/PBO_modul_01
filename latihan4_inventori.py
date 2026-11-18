class ManajerInventori:
    def __init__(self):
        # Menyimpan data inventori dalam format dictionary {nama_barang: jumlah_stok}
        self.inventori = {}

    def tambah_barang(self, nama_barang, jumlah):
        if jumlah <= 0:
            return "Jumlah barang yang ditambahkan harus lebih dari 0."
        
        if nama_barang in self.inventori:
            self.inventori[nama_barang] += jumlah
        else:
            self.inventori[nama_barang] = jumlah
        return f"Berhasil menambah {jumlah} unit '{nama_barang}'. Total stok: {self.inventori[nama_barang]}"

    def hapus_barang(self, nama_barang, jumlah):
        if nama_barang not in self.inventori:
            return f"Barang '{nama_barang}' tidak ditemukan di inventori."
        if jumlah <= 0:
            return "Jumlah pengurangan harus lebih dari 0."
        if jumlah > self.inventori[nama_barang]:
            return f"Stok '{nama_barang}' tidak mencukupi (tersisa {self.inventori[nama_barang]})."

        self.inventori[nama_barang] -= jumlah
        pesan = f"Berhasil mengurangi {jumlah} unit '{nama_barang}'."
        
        # Hapus item dari dictionary jika stok habis (0)
        if self.inventori[nama_barang] == 0:
            del self.inventori[nama_barang]
            pesan += " Stok habis, barang dihapus dari daftar."
        else:
            pesan += f" Sisa stok: {self.inventori[nama_barang]}."
        return pesan

    def lihat_inventori(self):
        if not self.inventori:
            return "Inventori saat ini kosong."
        
        daftar = ["=== Daftar Inventori ==="]
        for barang, stok in self.inventori.items():
            daftar.append(f"- {barang}: {stok} unit")
        return "\n".join(daftar)

# Demonstrasi semua method
gudang = ManajerInventori()

print(gudang.tambah_barang("Laptop Lenovo", 10))
print(gudang.tambah_barang("Mouse Wireless", 25))
print(gudang.tambah_barang("Laptop Lenovo", 5))
print()

print(gudang.lihat_inventori())
print()

print(gudang.hapus_barang("Mouse Wireless", 10))
print(gudang.hapus_barang("Laptop Lenovo", 30)) # Contoh uji coba jika stok kurang
print(gudang.hapus_barang("Laptop Lenovo", 15)) # Mengurangi sisa stok dengan pas
print()

print(gudang.lihat_inventori())