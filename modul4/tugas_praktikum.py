from abc import ABC, abstractmethod

# 1. Abstraction
class Pengguna(ABC):
    def __init__(self, nama):
        self.nama = nama

    @abstractmethod
    def akses(self):
        pass

# 2. Custom Exception
class PointTidakValidError(Exception):
    pass

# 3. Child Class Member
class Member(Pengguna):
    def __init__(self, nama, poin):
        super().__init__(nama)

        if poin < 0:
            raise PointTidakValidError(
                "Poin tidak boleh bernilai negatif!"
            )

        self.poin = poin

    def akses(self):
        return f"Hak akses member: {self.nama}"

    # Special Method __str__
    def __str__(self):
        return f"Member: {self.nama} - Poin: {self.poin}"

    # Special Method __add__
    def __add__(self, other):
        return self.poin + other.poin

    # Special Method __len__
    def __len__(self):
        return len(self.nama)

# 4. Exception Handling dan Input
def buat_member(nomor):
    while True:
        try:
            nama = input(
                f"Masukkan nama member {nomor}: "
            ).strip()

            if nama == "":
                raise ValueError("Nama tidak boleh kosong!")

            input_poin = input(
                f"Masukkan poin member {nomor}: "
            ).strip()

            if input_poin == "":
                raise ValueError("Poin tidak boleh kosong!")

            poin = int(input_poin)

            if poin < 0:
                raise PointTidakValidError(
                    "Poin tidak boleh bernilai negatif!"
                )

            return Member(nama, poin)

        except ValueError as error:
            print("Input salah:", error)

        except PointTidakValidError as error:
            print("Kesalahan poin:", error)

# 5. Program Utama
def main():
    print("=== PROGRAM DATA MEMBER ===")

    member1 = buat_member(1)
    member2 = buat_member(2)

    print("\n=== INFORMASI MEMBER ===")
    print(member1)
    print(member2)

    print("\n=== HAK AKSES ===")
    print(member1.akses())
    print(member2.akses())

    print("\n=== HASIL SPECIAL METHODS ===")
    print("Jumlah poin:", member1 + member2)
    print("Panjang nama member 1:", len(member1))


if __name__ == "__main__":
    main()
