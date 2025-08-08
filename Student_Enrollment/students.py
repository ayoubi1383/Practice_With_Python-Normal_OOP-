
from courses import * 
from EnrollmentError import *

class students :
    def __init__(self , name ):
        self.name = name 
        self.course_list  = []

    def enroll( self  , course):
        course.enroll_student(self)
        self.course_list.append(course)


if __name__ == "__main__" :

    c1 = courses("python" , 2)
    c2  = courses("c++" , 1)

    s1 = students("hande")
    s2 = students("taylor")
    s3 = students("amir")

    s1.enroll(c1)   
    s2.enroll(c2)
    s3.enroll(c2)  ## make an EnrollmentError
    
