class Student:
    def __init__(self, name, roll, marks):
        self.name = name          # Public
        self._roll = roll         # Protected
        self.__marks = marks      # Private

    def show(self):
        print(f"Name: {self.name}, Roll: {self._roll}, Marks: {self.__marks}")

    def update_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid Marks!")

student = Student("Amit", 101, 85)
student.show()
student.update_marks(98)
student.show()




    