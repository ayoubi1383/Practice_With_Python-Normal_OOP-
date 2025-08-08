from abc import ABC ,  abstractmethod

class person (ABC)  :
    def __init__(self , name ,  age , id_  ):
        self.id_ = id_
        self.name  = name 
        self.age  = age 
    
    def __str__(self) :
        return f"name : {self.name} ,  age : {self.age}"

    def edit_profile(self ,  name = None , age  = None) :
        self.name  =  name or self. name 
        self.age  =  age or self.age 

    @abstractmethod
    def describe_role(self) :
        pass


# if __name__ =="__main__" :
#     person1 = person("amir" , 20 , "1" )
#     person2 = person("amir" , 20 , "1")

#     print(person1)
#     print(person2)


