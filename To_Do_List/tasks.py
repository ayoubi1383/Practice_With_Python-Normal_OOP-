
##### to do list ##### 1

class tasks : 
    def __init__(self , title , status):
        self._id = 0
        self.title  = title
        self.status = status
    
    __str__  = lambda self : f"id : {self._id} ,  title : {self.title} ,  status : {self.status}"


if __name__ == "__main__" : 
    t1 = tasks ( "learn english" ,  False)
    print(t1)

