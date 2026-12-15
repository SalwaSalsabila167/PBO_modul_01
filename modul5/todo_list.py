import tkinter as tk
from tkinter import messagebox, simpledialog

# Class Tugas
class Tugas:
    def __init__(self, nama):
        self.nama = nama
        self.selesai = False

    def info(self):
        status = "Selesai" if self.selesai else "Belum selesai"
        return f"{self.nama} - {status}"

# Class Aplikasi To-Do List
class AplikasiTodoList:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi To-Do List")
        self.root.geometry("450x450")
        self.root.resizable(False, False)

        # List untuk menyimpan objek tugas
        self.daftar_tugas = []

        # Judul aplikasi
        tk.Label(
            root,
            text="MANAJEMEN TUGAS",
            font=("Arial", 16, "bold")
        ).pack(pady=15)

        # Input tugas
        tk.Label(root, text="Masukkan nama tugas:").pack()

        self.entry_tugas = tk.Entry(root, width=40)
        self.entry_tugas.pack(pady=8)

        # Tombol tambah
        tk.Button(
            root,
            text="Tambah Tugas",
            command=self.tambah_tugas
        ).pack(pady=5)

        # Daftar tugas
        tk.Label(
            root,
            text="Daftar Tugas:",
            font=("Arial", 11, "bold")
        ).pack(pady=8)

        self.listbox = tk.Listbox(
            root,
            width=48,
            height=10,
            font=("Arial", 10)
        )
        self.listbox.pack(pady=5)

        # Tombol pengelolaan tugas
        frame_tombol = tk.Frame(root)
        frame_tombol.pack(pady=12)

        tk.Button(
            frame_tombol,
            text="Edit",
            width=10,
            command=self.edit_tugas
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            frame_tombol,
            text="Hapus",
            width=10,
            command=self.hapus_tugas
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            frame_tombol,
            text="Tandai Selesai",
            width=15,
            command=self.tandai_selesai
        ).grid(row=0, column=2, padx=5)

    # Menampilkan ulang daftar tugas
    def tampilkan_tugas(self):
        self.listbox.delete(0, tk.END)

        for nomor, tugas in enumerate(self.daftar_tugas, start=1):
            self.listbox.insert(
                tk.END,
                f"{nomor}. {tugas.info()}"
            )

    # Menambah tugas
    def tambah_tugas(self):
        nama = self.entry_tugas.get().strip()

        if nama:
            tugas_baru = Tugas(nama)
            self.daftar_tugas.append(tugas_baru)

            self.entry_tugas.delete(0, tk.END)
            self.tampilkan_tugas()

            messagebox.showinfo(
                "Sukses",
                "Tugas berhasil ditambahkan!"
            )
        else:
            messagebox.showwarning(
                "Peringatan",
                "Nama tugas tidak boleh kosong!"
            )

    # Menghapus tugas
    def hapus_tugas(self):
        pilihan = self.listbox.curselection()

        if pilihan:
            indeks = pilihan[0]
            del self.daftar_tugas[indeks]
            self.tampilkan_tugas()

            messagebox.showinfo(
                "Sukses",
                "Tugas berhasil dihapus!"
            )
        else:
            messagebox.showwarning(
                "Peringatan",
                "Pilih tugas yang ingin dihapus!"
            )

    # Mengedit tugas
    def edit_tugas(self):
        pilihan = self.listbox.curselection()

        if pilihan:
            indeks = pilihan[0]
            tugas = self.daftar_tugas[indeks]

            nama_baru = simpledialog.askstring(
                "Edit Tugas",
                "Masukkan nama tugas baru:",
                initialvalue=tugas.nama
            )

            if nama_baru is not None:
                if nama_baru.strip():
                    tugas.nama = nama_baru.strip()
                    self.tampilkan_tugas()
                else:
                    messagebox.showwarning(
                        "Peringatan",
                        "Nama tugas tidak boleh kosong!"
                    )
        else:
            messagebox.showwarning(
                "Peringatan",
                "Pilih tugas yang ingin diedit!"
            )

    # Menandai tugas selesai
    def tandai_selesai(self):
        pilihan = self.listbox.curselection()

        if pilihan:
            indeks = pilihan[0]
            tugas = self.daftar_tugas[indeks]
            tugas.selesai = True

            self.tampilkan_tugas()
        else:
            messagebox.showwarning(
                "Peringatan",
                "Pilih tugas terlebih dahulu!"
            )


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiTodoList(root)
    root.mainloop()
