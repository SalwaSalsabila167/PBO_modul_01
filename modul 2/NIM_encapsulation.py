
# Praktikum Modul 2 - Encapsulation OOP

class Student:

    def __init__(self, sid, name, gpa=0.0):
        self.sid = sid
        self.name = name
        self._credits = 0
        self.__gpa = gpa

    # Getter GPA
    def get_gpa(self):
        return self.__gpa

    # Setter GPA
    def set_gpa(self, value):
        if not (0.0 <= value <= 4.0):
            raise ValueError("GPA harus antara 0.0 dan 4.0")
        self.__gpa = round(value, 2)

    # Method menambah credits
    def add_credits(self, n):
        if n < 0:
            raise ValueError("credits tidak boleh negatif")
        self._credits += n

    # Method classify
    def classify(self):
        if self.__gpa >= 3.5:
            return "Cum Laude"
        elif self.__gpa >= 2.5:
            return "Good"
        else:
            return "Remedial"


# Contoh penggunaan
if __name__ == "__main__":

    s = Student("202512019", "Salwa Salsabila", 3.1)

    print("Nama:", s.name)
    print("GPA Awal:", s.get_gpa())

    s.set_gpa(3.75)
    print("GPA Setelah Diubah:", s.get_gpa())

    s.add_credits(3)
    print("Credits:", s._credits)

    print("Klasifikasi:", s.classify())

    # Pengujian seluruh klasifikasi
    s.set_gpa(3.2)
    print("GPA 3.2:", s.classify())

    s.set_gpa(2.0)
    print("GPA 2.0:", s.classify())

    
