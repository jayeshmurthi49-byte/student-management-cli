import json

class StudentNotFoundError(Exception):
    pass

class Student:
    def __init__(self):
        self.students = {}
        self.removeStudents = []
        self.load_student()
        self.load_remove()

    def save_student(self):
        with open("student.json","w") as f:
            json.dump(self.students,f)

    def load_student(self):
        try:
            with open("student.json","r") as f:
                self.students = json.load(f)
                print("File Loaded")
        except FileNotFoundError:
            self.students = {}

    def save_removed(self):
        with open("Removed.json","w") as f:
            json.dump(self.removestudents,f)

    def load_remove(self):
        try:
            with open("Removed.json","r") as f:
                self.removestudents = json.load(f)
        except FileNotFoundError:
            self.removestudents = []

    def add_student(self,name,marks): # adds new student with name and marks to dictionary
        if name not in self.students:
            self.students[name] = marks
            self.save_student()
            print(f"name: {name} marks: {marks} Added Succesfully")
        else:
            print(f"{name} Already Exist")

    def remove_student(self,name):# removes student if found, raises error if not
        if name not in self.students:
            raise StudentNotFoundError(f"{name} Not Found")
        del self.students[name]
        self.removestudents.append(name)
        self.save_removed()
        self.save_student()
        print(f"{name} Deleted Succesfully")

    def search_student(self,name):# searches student by name, shows marks if found
        if name not in self.students:
            raise StudentNotFoundError(f"{name} Not Found")
        print(f"{name} Found : marks {self.students[name]}")


    def show_student(self):# displays all students with marks and grade
        if not self.students:
            print("Empty")
            return None
        for i,(name,marks) in enumerate(self.students.items(),start=1):
            grade = self.get_grade(marks)
            print(f"{i} name| {name} marks| {marks} grade| {grade}")

    def delete_student(self):# displays all removed students
        if not self.removestudents:
            print("Empty")
            return None
        for i,name in enumerate(self.removestudents,start=1):
            print(f"{i} : {name} this delete Student")

    def class_avg(self):# calculates and prints average marks of all students
        if not self.students:
            print("Empty")
            return None
        total = sum(self.students.values())
        print(f"This is Avg{total / len(self.students)}")

    def update_students(self,name,marks):#displays updated students with marks and grade
        if name not in self.students:
            raise StudentNotFoundError(f"{name} Not Found")
        self.students[name] = marks
        self.save_student()
        print(f"{name}  update mark: {self.students[name]}")

    def class_topper(self):#displays topper students with name and marks
        if not self.students:
            print("Empty")
            return None
        topper_name = None
        largest = 0
        for topper,marks in self.students.items():
            if marks > largest:
                topper_name = topper
                largest = marks
        print(f"Highest marks{largest} :Topper name:{topper_name}")

    def get_grade(self,marks): # returns grade A/B/C/D/F based on marks
        if marks >= 90:
            return "A"
        if marks >= 75:
            return "B"
        if marks >= 65:
            return "C"
        if marks >= 50:
            return "D"
        else:
            return "F"


def main():
    s = Student()
    while True:
        print("\n----students management system")
        print("1.Added Students")
        print("2. Remove-Students")
        print("3.delete_students")
        print("4.Search_students")
        print("5.Show_students")
        print("6.Class_Avg")
        print("7.topper_students")
        print("8.update_class")
        print("9 Exit")

        try:
            choice = int(input("Enter your number"))

            if choice == 1:
                name = input("Enter your name")
                marks = int(input("Enter your marks"))
                if marks < 0 or marks > 100:
                    print("Enter marks between 1 to 100")
                else:
                    s.add_student(name,marks)
            elif choice == 2:
                name = input("Enter you name")
                s.remove_student(name)
            elif choice == 3:
                s.delete_student()
            elif choice == 4:
                name = input("Enter your name")
                s.search_student(name)
            elif choice == 5:
                s.show_student()
            elif choice == 6:
                s.class_avg()
            elif choice == 7:
                s.class_topper()
            elif choice == 8:
                name = input("Enter the name")
                marks = int(input("Enter updated  marks"))
                s.update_students(name,marks)
            elif choice == 9:
                print("Goodbyee")
                break
            else:
                print("Enter the number between 1 to 9")

        except ValueError:
            print("Enter the number not str or anything else")
        except StudentNotFoundError as e:
            print(f"{e}")

main()
