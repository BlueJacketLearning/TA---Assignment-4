class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name}, {self.age} years old"


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def __str__(self):
        return f"Teacher: {self.name}, {self.age} years old, teaches {self.subject}"


class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)
        self.grade = grade

    def __str__(self):
        return f"Student: {self.name}, {self.age} years old, grade {self.grade}"


class School:
    def __init__(self, name):
        self.name = name
        self.members = []

    def add_member(self, person):
        self.members.append(person)

    def show_members(self):
        print(f"Members of {self.name}:")
        for member in self.members:
            print(" -", member)


# Example usage:
school = School("Sunrise High School")

teacher1 = Teacher("Mr. Smith", 40, "Math")
student1 = Student("Alice", 15, "10th Grade")
student2 = Student("Bob", 16, "11th Grade")

school.add_member(teacher1)
school.add_member(student1)
school.add_member(student2)

school.show_members()
