def operasi():
    print("=== OPERASI MATEMATIKA AMAN ===")
    print("Pilih operasi:")
    print("1. Pembagian")
    print("2. Perkalian")

    pilihan = input("Masukkan pilihan (1/2): ").strip()

    x = input("Masukkan angka pertama: ").strip()
    y = input("Masukkan angka kedua: ").strip()

    try:
        # Validasi input kosong
        if x == "" or y == "":
            raise ValueError("Input tidak boleh kosong!")

        # Mengubah input menjadi angka
        a = float(x)
        b = float(y)

        # Validasi angka positif
        if a < 0 or b < 0:
            raise ValueError("Hanya angka positif yang diperbolehkan!")

        # Menentukan operasi
        if pilihan == "1":
            hasil = a / b
        elif pilihan == "2":
            hasil = a * b
        else:
            raise ValueError("Pilihan operasi tidak valid!")

    except ValueError as ve:
        print("Input salah:", ve)

    except ZeroDivisionError:
        print("Penyebut tidak boleh nol pada pembagian!")

    except Exception as e:
        print("Terjadi kesalahan:", e)

    else:
        print("Hasil operasi:", hasil)

    finally:
        print("Selesai memproses input.")


if __name__ == "__main__":
    operasi()
