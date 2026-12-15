class Laptop:
    def nyalakan(self):
        return "Laptop berhasil dinyalakan"


class Smartphone:
    def nyalakan(self):
        return "Smartphone berhasil dinyalakan"


def tes_nyala(obj):
    print(obj.nyalakan())


# Demonstrasi duck typing
laptop = Laptop()
smartphone = Smartphone()

tes_nyala(laptop)
tes_nyala(smartphone)
