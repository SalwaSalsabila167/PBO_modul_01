import tkinter as tk
from tkinter import messagebox

class AplikasiGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Input Nama")
        self.root.geometry("350x220")

        # Label
        self.label = tk.Label(
            root,
            text="Masukkan Nama Anda",
            font=("Arial", 12)
        )
        self.label.pack(pady=15)

        # Entry
        self.entry = tk.Entry(root, width=35)
        self.entry.pack(pady=10)

        # Button Tampilkan
        self.button_tampilkan = tk.Button(
            root,
            text="Tampilkan",
            command=self.tampilkan_nama
        )
        self.button_tampilkan.pack(pady=5)

        # Button Hapus
        self.button_hapus = tk.Button(
            root,
            text="Hapus",
            command=self.hapus_input
        )
        self.button_hapus.pack(pady=5)

    def tampilkan_nama(self):
        nama = self.entry.get().strip()

        if nama:
            messagebox.showinfo(
                "Informasi",
                f"Halo, {nama}!"
            )
        else:
            messagebox.showwarning(
                "Peringatan",
                "Masukkan nama terlebih dahulu!"
            )

    def hapus_input(self):
        self.entry.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiGUI(root)
    root.mainloop()
