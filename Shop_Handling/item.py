
##### shop  handling ##### 1 

class item : 
    def __init__(self , id_i , name  , numbers , price ):
        self.id_i = id_i
        self.name = name
        self.numbers = numbers 
        self.price = price
    

    def __str__(self):
        return f" ID : {self.id_i} , name : {self.name}  , number : {self.numbers} , price : {self.price}"

    def get_name (self) : 
        print(f"name : {self.name}")

    def get_price (self) : 
        print(f"price : {self.price}")

        
if __name__ == "__main__" :
    item1  = item(1, "A" , 13 , 200)
    print(item1.price)
    print(item1)
    item1.get_name()
    item1.get_price()

