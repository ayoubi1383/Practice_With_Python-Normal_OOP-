
from manager import *
def main():
    manager1 = inventoryManager()
    while True : 
        cmd = input("add / remove / display / edit / search / details / exit ==> wich one you choose ?   ")

        if cmd == "add":
            id_i , name ,  number , price  = input("info: ").split(",")
            #1,amir,13,22000
            manager1.add_item(id_i , name , int(number) , int(price))
        elif cmd == "remove":
            id_i = input("enter your id for remove : ")
            manager1.remove_item(id_i)
        elif cmd == "display":
            manager1.display_items() 
        elif cmd == "edit":
            id_i = input("enter your id for edit : ")
            manager1.edit_item(id_i)
        elif cmd == "search":
            name = input("enter your name for search : ")
            manager1.search_item(name)
        elif cmd == "details":
            manager1.details()
        elif cmd == "":
            continue
        elif cmd == "exit":
            break
        else : 
            print(f"{cmd} not found !!!")


if __name__ == "__main__" :
    main()