
##### shop handling ##### 2 

from item import * 
class inventoryManager:
    def __init__(self):
        self.items = {}
    
    def add_item(self ,  id_i  , name ,  numbers ,  price ) :
        new_item   = item(id_i , name , numbers , price)
        if new_item.id_i not in self.items :
            self.items[new_item.id_i] = new_item
            print("added !")
        else : 
            print("this id already existe !!!")

    def remove_item(self , id_i) :
        if id_i in self.items :
            del self.items[id_i]
            print("removed !!!")
        else :
            print("not found id !!!")
    
    def display_items(self):
        flag = False
        for i in self.items.values() :
            print(i)
            flag = True
        if not flag :
            print("the list is empty !!!")
    
    def edit_item(self , id_i) :
        if id_i in self.items : 
            new_name = input("new name : ")
            new_number = input("new number :")
            new_price = input("new price : ")
            self.items[id_i].name = new_name or self.items[id_i].name
            self.items[id_i].numbes = int(new_number or self.items[id_i].numbers)
            self.items[id_i].price = int(new_price or self.items[id_i].price)
            print("edited !!!")
        else:
            print("not found id for edit !!")
    
    def search_item(self ,  name ) :
        flag = False
        for item in self.items.values() :
            if name  ==  item.name :
                print(item)
                flag = True
        if not flag :
            print(f"{name} not found !! ")

    def details(self) :
        len_counter  = len(self.items)
        print(f"the count of price item is : {len_counter}")
        ## way 1 ==> 
        """listOfPrice = []
        for i in self.items.values() :
            listOfPrice.append(i.price)
        print(listOfPrice)"""

        ## way 2 ==> 
        listOfPrice  = [i.price for i in self.items.values()]

        totalPrice = sum(listOfPrice)
        print(f"the total of price is : {totalPrice}")



if __name__ == "__main__" :
    m1  = inventoryManager()    # create object
    print(m1.items)
    m1.add_item("1", "A" , 13 , 500) 
    m1.add_item("2", "B" , 13 , 300)
    m1.add_item("3", "C" , 22 , 600)
    """print(m1.items["1"])
    m1.remove_item("1")   #remove item in dictionary ! 
    print(m1.items)"""
    m1.display_items()
    # id_checker = input("enter the id for edit : ")
    # m1.edit_item(id_checker)
    """m1.search_item("A")"""
    m1.details()

