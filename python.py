import json

class StudentNotFoundError(Exception):
    pass

class Student:
    def __init__(self):
        self.students = {}
        self.deletestudents = []
        self.load_student()
        self.del_load()

    def save_student(self):
        with open("Student.json","w") as f:
            json.dump(self.students,f)

    def load_student(self):
        try:
            with open("Student.json","r") as f:
                self.students = json.load(f)
                print("Files is loaded")
        except FileNotFoundError:
            self.students = {}

    def del_save(self):
        with open("del_students.json","w") as f:
            json.dump(self.deletestudents,f)

    def del_load(self):
        try:
            with open("del_students.json","r") as f:
                self.deletestudents = json.load(f)
        except FileNotFoundError:
            self.deletestudents = []

    def add_student(self,name,marks):
        if name not in self.students:
            self.students[name] = marks
            self.save_student()
            print(f"name: {name} marks: {marks} Added Succesfully")
        else:
            print(f"{name} Already exist")

    def remove_students(self,name):
        if name not in self.students:
            raise StudentNotFoundError(f"{name} Not Found")
        del self.students[name]
        self.deletestudents.append(name)
        self.save_student()
        self.del_save()
        print(f"{name} Removed Succesfully")

    def search_student(self,name):
        if name not in self.students:
            raise StudentNotFoundError(f"{name} Not Found")
        print(f"{name} is Found: marks {self.students[name]}")

    def show_student(self):
        if not self.students:
            print("Empty")
            return None
        for i,(name,marks) in enumerate(self.students.items(),start=1):
            grade1 = self.grade(marks)
            print(f"{i} name: {name} marks: {marks}Grade: {grade1} ")

    def del_show(self):
        if not self.deletestudents:
            print("Empty")
            return None
        for name in self.deletestudents:
            print(f"name|{name} Deleted Student")

    def class_avg(self):
        if not self.students:
            print("Empty")
            return None
        total = sum(self.students.values())
        print(f"AVG marks {total / len(self.students)}")

    def status_update(self,name,marks):
        if name not in self.students:
            print("Empty")
            return None
        self.students[name] = marks
        self.save_student()
        print(f"name:{name} Updated marks:{marks}")

    def class_topper(self):
        if not self.students:
            print("Empty")
            return None
        largest = -1
        topper = None
        for name,marks in self.students.items():
            if marks > largest:
                largest = marks
                topper = name
        print(f"topper: {topper} Topper marks: {largest}")


    def grade(self,marks):
        if marks >= 90:
            return "A"
        elif marks >= 80:
            return "B"
        elif marks >= 70:
            return "C"
        elif marks >= 60:
            return "D"
        elif marks >= 50:
            return "E"
        else:
            return "F"


def main():
    s = Student()

    while True:
        print("------Student management----------")
        print("1.Add Student")
        print("2.Removed Student")
        print("3.search Student")
        print("4.show_student")
        print("5.show_delete_student")
        print("6.class_avg")
        print("7.topper")
        print("8.update_students")
        print("9.Exit")

        try:
            choice = int(input("Enter your number:= "))
            if choice == 1:
                name = input("Enter your name")
                marks = int(input("Enter your marks"))
                if marks < 0 or marks > 100:
                    print("Enter the marks under (0 to 100)")
                else:
                    s.add_student(name,marks)
            elif choice == 2:
                name = input("Enter your name")
                s.remove_students(name)
            elif choice == 3:
                name = input("Enter your name")
                s.search_student(name)
            elif choice == 4:
                s.show_student()
            elif choice == 5:
                s.del_show()
            elif choice == 6:
                s.class_avg()
            elif choice == 7:
                s.class_topper()
            elif choice == 8:
                name = input("Enter your name")
                marks = int(input("Enter your marks"))
                s.status_update(name,marks)
            elif choice == 9:
                print("Goodbye")
                break
            else:
                print("please enter the number between 1 to 9")

        except ValueError:
            print("Enter the number")
        except StudentNotFoundError as e:
            print(f"{e}")


main()
