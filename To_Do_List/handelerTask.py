
##### to do list ##### 2

from tasks import * 
class handelerTask : 
    def __init__(self):
        self.items = {}
        self._id = 0

    def add_task(self  ,   title ,  status = False ) :
        new_task = tasks( title , status )
        self._id+=1
        new_task._id = self._id
        self.items[self._id] = new_task
        print("added task!!")

    def display(self) : 
        for i in self.items.values():
            print(i)

    def remove_task (self , _id ) :
        if _id in self.items :
            del self.items[_id]
            print("remove it successfully !!")
        # Get all keys greater than the deleted ID and sort them
        keys_to_update = sorted(k for k in self.items if k > _id)
        for key in keys_to_update:
            new_key = key - 1
            old_task  = self.items[key]
            old_task._id = new_key
            # Update the dictionary
            del self.items[key]
            self.items[new_key] = old_task
        else :
            print(f"the task with id :{_id} not found !!")

    def edit_task (self  , _id ):
        if _id in self.items :
            if not self.items[_id].status :
                new_title = input("enter your new task : ") or self.items[_id].title 
                self.items[_id].title  = new_title
            else: 
                print(f"you done this task with id : {_id}")
        else :
            print(f"the task with id :{_id} not found !!")

    def done_task (self , _id) :
        if _id in self.items :
            if not self.items[_id].status :
                self.items[_id].status  = True
            else: 
                print(f"you done this task with id : {_id}")
        else :
            print(f"the task with id :{_id} not found !!")
    
    

handeler1 = handelerTask()
handeler1.add_task("listen music1" )
handeler1.add_task("listen music2" , False)
handeler1.add_task("listen music3" , False)
handeler1.add_task("listen music4" )
handeler1.add_task("listen music5"  , True)
handeler1.add_task("listen music6" )

# handeler1.edit_task(3)
# handeler1.remove_task(3)
# handeler1.done_task(5)
handeler1.display()
