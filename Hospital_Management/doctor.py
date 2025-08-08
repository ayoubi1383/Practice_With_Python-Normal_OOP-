from person import * 

class doctor(person)  : 
    last_id = 1001
    def __init__(self, name, age ):
        d_id = "D" + str(doctor.last_id)
        super().__init__(name, age, d_id)
        doctor.last_id += 1
    
    def describe_role(self):
        print(f"{self.name} is a doctor !!! ")

if __name__ == "__main__" :
    doctor1 = doctor("taylor" , 35  )
    doctor2 = doctor("hande" , 33  )
    print(doctor1)

    print(doctor1.id_ , doctor2.id_)

    doctor1.describe_role()