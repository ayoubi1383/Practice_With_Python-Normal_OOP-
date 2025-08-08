from person import * 

class patient(person) :
    last_id = 1001
    def __init__(self, name, age , history):
        p_id = "P" + str(patient.last_id)
        super().__init__(name, age, p_id)
        self.__history = history 
        patient.last_id += 1

    @property           ## getter for __history 
    def history(self) :
        return self.__history 
    
    @history.setter     ## setter for __history 
    def history(self , new_history) :
        if new_history != None and isinstance(new_history , str) : # for checking type of new_history
            self.__history = new_history
        else :
            raise ValueError("Invalid !!!")
        
    def edit_profile(self, name=None, age=None , history = None):
        super().edit_profile(name, age)
        self.history = history or self.history

    def  describe_role(self):
        print(f"{self.name} is a patient !!! ")

if __name__ =="__main__" :
    patient1 = patient("amir" , 20 , "history1")
    patient2 = patient("taylor" , 35 , "history2")

    patient1.history = "h2" 
    print(patient1.history)

    print(patient1.id_) 
    print(patient2.id_) 

    patient1.edit_profile(name = "amirhossein" ,  age= 20 ,  history= "history1234")
    print(patient1.history)
    print(patient1)

    patient1.describe_role()
