from patient import * 
from nurse import * 
from doctor import * 


class hospital :
    def __init__(self , name ):
        self.name  =  name 
        self.entities  = {
            "doctors" : {} ,
            "nurses" : {} , 
            "patients" : {}
        }

    def add_person (self , obj) :
        keys = type(obj).__name__ + "s"
        self.entities[keys][obj.id_] = obj

    @staticmethod
    def show_info(obj_type ,data ):
        print("_" * 10 + obj_type + "_" * 10) 
        for k,v in data.items() :
                print(f"{k} : {v}")
        if not data :
            print("Empty !!")

    def display(self , obj_type = None) :
        if obj_type :
            obj_type += "s"
            try : 
                data = self.entities[obj_type]
            except :
                print(f"** {obj_type} ** is not valid !!! ")
            else :
                self.show_info(obj_type , data)
        else :
            for categories , valueOfKeys in self.entities.items() :
                self.show_info(categories , valueOfKeys)
    
    def remove(self ,  obj_id ) :
        for group  in self.entities.values() :
            if obj_id in group :
                del  group [obj_id]
                return f"{obj_id} removed !!"
        return "not found !!! "
    ###    very important fumction !!!
    def search(self ,  **var ) :
        result = []
        for group  in self.entities.values() :
            for obj  in group.values() :
                flag  = True
                for attr ,  value  in var.items() :
                    if getattr(obj , attr , None) != value :
                        flag = False
                        break
                if flag :
                    result.append(obj)
        return result



if __name__ == "__main__" :
    hospital1 = hospital("hospital115")
    d1 = doctor("taylor" , 35 )
    n1 = nurse("hande" , 31 , "d1")
    p1 = patient("taylor" , 20 , "h2")
    p2 = patient("amirhossein" , 22 , "h1")
    n2 = nurse("taylor" , 31 , "d1")

    hospital1.add_person(d1)
    hospital1.add_person(n1)
    hospital1.add_person(p1)
    hospital1.add_person(p2)
    hospital1.add_person(n2)


    # hospital1.display() ## or we can search it   "doctor"  or "doc!!"

    for i in hospital1.search(name  = "taylor"):
        print(i)