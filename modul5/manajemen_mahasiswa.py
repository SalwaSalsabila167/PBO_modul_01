import tkinter as tk
from tkinter import ttk, messagebox, filedialog

# ==============================
# CLASS MAHASISWA
# ==============================
class Mahasiswa:
    def __init__(self, nim, nama, jurusan, ipk):
        self.nim = nim
        self.nama = nama
        self.jurusan = jurusan
        self.ipk = ipk

    def info(self):
        return (
            f"NIM: {self.nim}\n"
            f"Nama: {self.nama}\n"
            f"Jurusan: {self.jurusan}\n"
            f"IPK: {self.ipk:.2f}"
        )

    def update_ipk(self, ipk_baru):
        self.ipk = ipk_baru

# ==============================
# APLIKASI GUI
# ==============================
class AplikasiMahasiswa:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Manajemen Mahasiswa")
        self.root.geometry("950x650")
        self.root.configure(bg="#F5F1E8")

        # Dictionary untuk menyimpan objek mahasiswa
        self.daftar_mahasiswa = {}

        self.buat_gui()

    # Membuat tampilan GUI
    def buat_gui(self):
        judul = tk.Label(
            self.root,
            text="SISTEM MANAJEMEN MAHASISWA",
            font=("Arial", 18, "bold"),
            bg="#F5F1E8",
            fg="#333333"
        )
        judul.pack(pady=15)

        # Frame input
        frame_input = tk.LabelFrame(
            self.root,
            text="Data Mahasiswa",
            font=("Arial", 11, "bold"),
            bg="#F5F1E8",
            padx=15,
            pady=10
        )
        frame_input.pack(fill="x", padx=20, pady=5)

        self.entries = {}

        fields = ["NIM", "Nama", "Jurusan", "IPK"]

        for i, field in enumerate(fields):
            tk.Label(
                frame_input,
                text=field,
                bg="#F5F1E8"
            ).grid(row=i, column=0, sticky="w", pady=5)

            entry = tk.Entry(frame_input, width=35)
            entry.grid(row=i, column=1, pady=5, padx=10)

            self.entries[field] = entry

        # Tombol CRUD
        frame_tombol = tk.Frame(frame_input, bg="#F5F1E8")
        frame_tombol.grid(row=0, column=2, rowspan=4, padx=25)

        tk.Button(
            frame_tombol,
            text="Tambah",
            width=15,
            command=self.tambah_mahasiswa
        ).pack(pady=4)

        tk.Button(
            frame_tombol,
            text="Update",
            width=15,
            command=self.update_mahasiswa
        ).pack(pady=4)

        tk.Button(
            frame_tombol,
            text="Hapus",
            width=15,
            command=self.hapus_mahasiswa
        ).pack(pady=4)

        tk.Button(
            frame_tombol,
            text="Reset",
            width=15,
            command=self.reset_input
        ).pack(pady=4)

        # Frame pencarian dan filter
        frame_cari = tk.LabelFrame(
            self.root,
            text="Pencarian dan Filter",
            bg="#F5F1E8",
            padx=10,
            pady=10
        )
        frame_cari.pack(fill="x", padx=20, pady=8)

        tk.Label(
            frame_cari,
            text="Cari NIM/Nama:",
            bg="#F5F1E8"
        ).pack(side="left")

        self.entry_cari = tk.Entry(frame_cari, width=20)
        self.entry_cari.pack(side="left", padx=5)

        tk.Button(
            frame_cari,
            text="Cari",
            command=self.cari_mahasiswa
        ).pack(side="left", padx=3)

        tk.Label(
            frame_cari,
            text="Filter Jurusan:",
            bg="#F5F1E8"
        ).pack(side="left", padx=(15, 0))

        self.entry_filter = tk.Entry(frame_cari, width=18)
        self.entry_filter.pack(side="left", padx=5)

        tk.Button(
            frame_cari,
            text="Filter",
            command=self.filter_jurusan
        ).pack(side="left", padx=3)

        tk.Button(
            frame_cari,
            text="Tampilkan Semua",
            command=self.tampilkan_semua
        ).pack(side="left", padx=5)

        # Tabel mahasiswa
        frame_tabel = tk.Frame(self.root)
        frame_tabel.pack(fill="both", expand=True, padx=20, pady=5)

        kolom = ("nim", "nama", "jurusan", "ipk")

        self.tabel = ttk.Treeview(
            frame_tabel,
            columns=kolom,
            show="headings"
        )

        self.tabel.heading("nim", text="NIM")
        self.tabel.heading("nama", text="Nama")
        self.tabel.heading("jurusan", text="Jurusan")
        self.tabel.heading("ipk", text="IPK")

        self.tabel.column("nim", width=130)
        self.tabel.column("nama", width=200)
        self.tabel.column("jurusan", width=200)
        self.tabel.column("ipk", width=100)

        scrollbar = ttk.Scrollbar(
            frame_tabel,
            orient="vertical",
            command=self.tabel.yview
        )

        self.tabel.configure(yscrollcommand=scrollbar.set)

        self.tabel.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.tabel.bind(
            "<<TreeviewSelect>>",
            self.pilih_mahasiswa
        )

        # Frame fitur tambahan
        frame_tambahan = tk.Frame(self.root, bg="#F5F1E8")
        frame_tambahan.pack(pady=10)

        tk.Button(
            frame_tambahan,
            text="Rata-rata IPK",
            command=self.hitung_rata_rata
        ).pack(side="left", padx=5)

        tk.Button(
            frame_tambahan,
            text="IPK Tertinggi",
            command=self.ipk_tertinggi
        ).pack(side="left", padx=5)

        tk.Button(
            frame_tambahan,
            text="Export TXT",
            command=self.export_data
        ).pack(side="left", padx=5)

    # Mengambil dan memvalidasi input
    def ambil_input(self):
        nim = self.entries["NIM"].get().strip()
        nama = self.entries["Nama"].get().strip()
        jurusan = self.entries["Jurusan"].get().strip()
        ipk_text = self.entries["IPK"].get().strip()

        if not nim or not nama or not jurusan or not ipk_text:
            raise ValueError("Semua data harus diisi!")

        try:
            ipk = float(ipk_text)
        except ValueError:
            raise ValueError("IPK harus berupa angka!")

        if ipk < 0 or ipk > 4:
            raise ValueError("IPK harus berada antara 0 sampai 4!")

        return nim, nama, jurusan, ipk

    # CREATE
    def tambah_mahasiswa(self):
        try:
            nim, nama, jurusan, ipk = self.ambil_input()

            if nim in self.daftar_mahasiswa:
                messagebox.showwarning(
                    "Peringatan",
                    "NIM sudah terdaftar!"
                )
                return

            mahasiswa = Mahasiswa(nim, nama, jurusan, ipk)
            self.daftar_mahasiswa[nim] = mahasiswa

            self.tampilkan_semua()
            self.reset_input()

            messagebox.showinfo(
                "Berhasil",
                "Data mahasiswa berhasil ditambahkan!"
            )

        except ValueError as error:
            messagebox.showerror("Validasi Input", str(error))

    # READ
    def tampilkan_semua(self):
        self.tabel.delete(*self.tabel.get_children())

        for mahasiswa in self.daftar_mahasiswa.values():
            self.tabel.insert(
                "",
                "end",
                values=(
                    mahasiswa.nim,
                    mahasiswa.nama,
                    mahasiswa.jurusan,
                    f"{mahasiswa.ipk:.2f}"
                )
            )

    # UPDATE
    def update_mahasiswa(self):
        try:
            nim, nama, jurusan, ipk = self.ambil_input()

            if nim not in self.daftar_mahasiswa:
                messagebox.showwarning(
                    "Peringatan",
                    "Pilih data mahasiswa yang ingin diubah!"
                )
                return

            mahasiswa = self.daftar_mahasiswa[nim]
            mahasiswa.nama = nama
            mahasiswa.jurusan = jurusan
            mahasiswa.update_ipk(ipk)

            self.tampilkan_semua()
            self.reset_input()

            messagebox.showinfo(
                "Berhasil",
                "Data mahasiswa berhasil diperbarui!"
            )

        except ValueError as error:
            messagebox.showerror("Validasi Input", str(error))

    # DELETE
    def hapus_mahasiswa(self):
        nim = self.entries["NIM"].get().strip()

        if nim not in self.daftar_mahasiswa:
            messagebox.showwarning(
                "Peringatan",
                "Pilih mahasiswa yang ingin dihapus!"
            )
            return

        konfirmasi = messagebox.askyesno(
            "Konfirmasi",
            "Yakin ingin menghapus data ini?"
        )

        if konfirmasi:
            del self.daftar_mahasiswa[nim]
            self.tampilkan_semua()
            self.reset_input()

            messagebox.showinfo(
                "Berhasil",
                "Data mahasiswa berhasil dihapus!"
            )

    # Pencarian berdasarkan NIM atau Nama
    def cari_mahasiswa(self):
        kata = self.entry_cari.get().strip().lower()

        if not kata:
            messagebox.showwarning(
                "Peringatan",
                "Masukkan NIM atau nama yang dicari!"
            )
            return

        self.tabel.delete(*self.tabel.get_children())

        for mahasiswa in self.daftar_mahasiswa.values():
            if (
                kata in mahasiswa.nim.lower()
                or kata in mahasiswa.nama.lower()
            ):
                self.tabel.insert(
                    "",
                    "end",
                    values=(
                        mahasiswa.nim,
                        mahasiswa.nama,
                        mahasiswa.jurusan,
                        f"{mahasiswa.ipk:.2f}"
                    )
                )

    # Filter berdasarkan jurusan
    def filter_jurusan(self):
        jurusan = self.entry_filter.get().strip().lower()

        if not jurusan:
            messagebox.showwarning(
                "Peringatan",
                "Masukkan jurusan yang ingin difilter!"
            )
            return

        self.tabel.delete(*self.tabel.get_children())

        for mahasiswa in self.daftar_mahasiswa.values():
            if jurusan in mahasiswa.jurusan.lower():
                self.tabel.insert(
                    "",
                    "end",
                    values=(
                        mahasiswa.nim,
                        mahasiswa.nama,
                        mahasiswa.jurusan,
                        f"{mahasiswa.ipk:.2f}"
                    )
                )

    # Memilih data dari tabel
    def pilih_mahasiswa(self, event):
        pilihan = self.tabel.selection()

        if not pilihan:
            return

        data = self.tabel.item(pilihan[0], "values")

        self.reset_input()

        self.entries["NIM"].insert(0, data[0])
        self.entries["Nama"].insert(0, data[1])
        self.entries["Jurusan"].insert(0, data[2])
        self.entries["IPK"].insert(0, data[3])

    # Mengosongkan input
    def reset_input(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)

    # Menghitung rata-rata IPK
    def hitung_rata_rata(self):
        if not self.daftar_mahasiswa:
            messagebox.showinfo(
                "Informasi",
                "Belum ada data mahasiswa!"
            )
            return

        total = sum(
            m.ipk for m in self.daftar_mahasiswa.values()
        )

        rata_rata = total / len(self.daftar_mahasiswa)

        messagebox.showinfo(
            "Rata-rata IPK",
            f"Rata-rata IPK mahasiswa: {rata_rata:.2f}"
        )

    # Menampilkan IPK tertinggi
    def ipk_tertinggi(self):
        if not self.daftar_mahasiswa:
            messagebox.showinfo(
                "Informasi",
                "Belum ada data mahasiswa!"
            )
            return

        terbaik = max(
            self.daftar_mahasiswa.values(),
            key=lambda m: m.ipk
        )

        messagebox.showinfo(
            "IPK Tertinggi",
            terbaik.info()
        )

    # Export data ke file teks
    def export_data(self):
        if not self.daftar_mahasiswa:
            messagebox.showwarning(
                "Peringatan",
                "Tidak ada data untuk diekspor!"
            )
            return

        lokasi = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text File", "*.txt")],
            initialfile="data_mahasiswa.txt"
        )

        if not lokasi:
            return

        try:
            with open(lokasi, "w", encoding="utf-8") as file:
                file.write("DATA MAHASISWA\n")
                file.write("========================\n\n")

                for mahasiswa in self.daftar_mahasiswa.values():
                    file.write(mahasiswa.info())
                    file.write("\n\n")

            messagebox.showinfo(
                "Berhasil",
                "Data berhasil diekspor ke file teks!"
            )

        except OSError as error:
            messagebox.showerror(
                "Gagal Export",
                str(error)
            )


# Menjalankan aplikasi
if __name__ == "__main__":
    root = tk.Tk()
    aplikasi = AplikasiMahasiswa(root)
    root.mainloop()

