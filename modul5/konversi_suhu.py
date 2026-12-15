import tkinter as tk
from tkinter import messagebox

class KonversiSuhu:
    def __init__(self, root):
        self.root = root
        self.root.title("Konversi Suhu")
        self.root.geometry("350x250")
        self.root.resizable(False, False)

        # Label judul
        self.label_judul = tk.Label(
            root,
            text="Konversi Celsius ke Fahrenheit",
            font=("Arial", 12, "bold")
        )
        self.label_judul.pack(pady=15)

        # Label input
        self.label_input = tk.Label(
            root,
            text="Masukkan Suhu Celsius:"
        )
        self.label_input.pack()

        # Entry input
        self.entry_celsius = tk.Entry(
            root,
            width=25,
            justify=tk.CENTER
        )
        self.entry_celsius.pack(pady=10)

        # Tombol konversi
        self.button_konversi = tk.Button(
            root,
            text="Konversi",
            command=self.konversi
        )
        self.button_konversi.pack(pady=5)

        # Label hasil
        self.label_hasil = tk.Label(
            root,
            text="Hasil: -",
            font=("Arial", 11, "bold")
        )
        self.label_hasil.pack(pady=10)

    def konversi(self):
        input_suhu = self.entry_celsius.get().strip()

        try:
            if input_suhu == "":
                raise ValueError("Input suhu tidak boleh kosong!")

            celsius = float(input_suhu)

            # Rumus Celsius ke Fahrenheit
            fahrenheit = (celsius * 9 / 5) + 32

            self.label_hasil.config(
                text=f"Hasil: {fahrenheit:.2f} °F"
            )

        except ValueError:
            messagebox.showerror(
                "Input Tidak Valid",
                "Masukkan suhu dalam bentuk angka yang benar!"
            )

    def hapus(self):
        self.entry_celsius.delete(0, tk.END)
        self.label_hasil.config(text="Hasil: -")


if __name__ == "__main__":
    root = tk.Tk()
    app = KonversiSuhu(root)
    root.mainloop()
