class Person: 
    def __init__ (self,name,age):
        self.name = name
        self.age = age
    def display_info(self):
        print("Name : ", self.name, "/n Age: ",self.age)
class Student(Person):
    def __init__ (self,name,age,student_id,course,marks):
        super().__init__(name,age)
        self.student_id = student_id
        self.course = course
        self.marks = marks
    def calculate_grade(self):
        if self.marks >= 90:
            print("A Grade")
        elif self.marks >= 75 and self.marks < 90:
            print("B Grade")
        elif self.marks >= 50 and self.marks < 75:
            print("C Grade")
        elif self.marks < 50:
            print("Fail")
    def display_student(self):
        print("Student Name : ",self.name)
        print("Id : ",self.student_id)
        print("Course : ",self.course)
        print("Marks : ",self.marks)
        print("Grade : ",self.calculate_grade())
class GraduateStudent(Student):
    def __init__ (self,name,age,student_id,course,marks,research_topic):
        super().__init__(name,age,student_id,course,marks)
        self.research_topic = research_topic
    def display_research(self):
        self.display_student()
        print("Research Topic : ",self.research_topic)