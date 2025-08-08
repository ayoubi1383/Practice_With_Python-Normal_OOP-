from person import * 

class nurse(person)  :
    last_id = 1001
    def __init__(self, name, age , department):
        n_id = "N" + str(nurse.last_id)
        super().__init__(name, age, n_id)
        self.department = department 
        nurse.last_id += 1
    
    def __str__(self):
        return f"{super().__str__()} , department : {self.department}"

    def edit_profile(self, name=None, age=None , department = None):
        super().edit_profile(name, age)
        self.department = department or self.department
    
    def describe_role(self):
        print(f"{self.name} is a nurse !!!")


if __name__ == "__main__" :
    nurse1 = nurse("hande" , 31, "department1"  )
    nurse2 = nurse("hande" , 31, "department1"  )

    print(nurse1)
    print(nurse1.id_ , nurse2.id_)