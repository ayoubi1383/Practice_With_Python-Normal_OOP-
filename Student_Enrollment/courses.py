
from EnrollmentError import *

class courses :
    def __init__(self , name ,  max_students ):
        self.name = name 
        self.max_students  = max_students
        self.enrolled_student = []

    def enroll_student (self , student) :
        if  self.max_students <= len(self.enrolled_student) :
            raise EnrollmentError(self , "this course is full now !!")
        self.enrolled_student.append(student)

 