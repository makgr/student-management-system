"""Student Management System - Python OOP assignment."""


class Student:
    def __init__(self, name, student_id, email, age, department):
        self.name = name
        self.student_id = student_id
        self.__email = email      # Encapsulation: private attribute
        self.age = age
        self.department = department
        self.__marks = []         # Encapsulation: private attribute

    # Getter / setter for the private email
    def get_email(self):
        return self.__email

    def set_email(self, email):
        if "@" not in email:
            raise ValueError("Invalid email")
        self.__email = email

    # Method Overloading: works with one mark or many marks (*args)
    def add_marks(self, *marks):
        for m in marks:
            if not 0 <= m <= 100:
                raise ValueError(f"Mark must be 0-100, got {m}")
            self.__marks.append(m)

    def get_marks(self):
        return list(self.__marks)  # copy, so outside code can't change the private list

    def average(self):
        return sum(self.__marks) / len(self.__marks) if self.__marks else 0

    def calculate_result(self, pass_mark=40):
        avg = self.average()
        return f"PASS ({avg:.2f})" if avg >= pass_mark else f"FAIL ({avg:.2f})"

    def get_student_type(self):
        return "General Student"

    # Method Overloading: default argument + **kwargs for extra fields
    def display_info(self, show_marks=False, **extra):
        print(f"--- {self.get_student_type()} ---")
        print(f"Name       : {self.name}")
        print(f"ID         : {self.student_id}")
        print(f"Email      : {self.__email}")
        print(f"Age        : {self.age}")
        print(f"Department : {self.department}")
        if show_marks:
            print(f"Marks      : {self.__marks}")
        for key, value in extra.items():
            print(f"{key.replace('_', ' ').title():<11}: {value}")
        print(f"Result     : {self.calculate_result()}")


class UndergraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, semester):
        super().__init__(name, student_id, email, age, department)
        self.semester = semester

    # Method Overriding
    def get_student_type(self):
        return "Undergraduate Student"

    def display_info(self, show_marks=False, **extra):
        super().display_info(show_marks, semester=self.semester, **extra)


class GraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, research_topic):
        super().__init__(name, student_id, email, age, department)
        self.research_topic = research_topic

    # Method Overriding
    def get_student_type(self):
        return "Graduate Student"

    # Method Overriding: graduates need a higher pass mark
    def calculate_result(self, pass_mark=60):
        return super().calculate_result(pass_mark)

    def display_info(self, show_marks=False, **extra):
        super().display_info(show_marks, research_topic=self.research_topic, **extra)


if __name__ == "__main__":
    # Class & Object
    ug = UndergraduateStudent("Rahim", "UG101", "rahim@mail.com", 20, "CSE", semester=4)
    gr = GraduateStudent("Karim", "GR201", "karim@mail.com", 25, "EEE", research_topic="Machine Learning")

    ug.add_marks(75)               # one argument
    ug.add_marks(60, 85, 90)       # many arguments
    gr.add_marks(55, 58, 52)

    # Polymorphism: same method calls, different behavior
    for s in [ug, gr]:
        s.display_info(show_marks=True)
        print()

    # Encapsulation: private attribute can't be accessed directly
    try:
        print(ug.__email)
    except AttributeError:
        print("Cannot access __email directly. Using getter:", ug.get_email())

    ug.set_email("rahim.new@mail.com")
    print("Updated email:", ug.get_email())

    # Quick self-check
    assert ug.get_student_type() == "Undergraduate Student"
    assert gr.calculate_result().startswith("FAIL")   # avg 55 < 60
    assert ug.calculate_result().startswith("PASS")
