
from courses import *

class EnrollmentError (Exception) :
    def __init__(self ,  course  ,  msg ="Failed !!!") :
        self.course = course
        self.msg  =f"{self.course.name} : {msg}"
        super().__init__(self.msg)
