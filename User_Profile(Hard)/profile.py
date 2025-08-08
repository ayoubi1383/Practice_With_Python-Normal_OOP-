
#### User profile ###
# username  , password ,  email ,  age ,  is_login 
# login ,  logout ,  update_email , change_password ,  display 
from datetime import *

class UserProfile :
    user_count = 0
    def __init__(self , username  , password ,  email ,  age):
        self.username = username
        self.password = password
        self.is_valid_email(email)
        self.email = email
        self.age = age
        self.is_login = False
        self.logs = []
        
    
    def login(self, username ,  password ):
        if self.is_login :
            print ("you are already login")
        elif username == self.username and password == self.password :
            self.is_login = True
            self.logs.append(f"logged in at {datetime.now()}")
            print(f"welcome {self.username}")
            UserProfile.user_count += 1
        else : 
            print("your  username or password is not correct !!")
    
    def logout(self) :
        if self.is_login :
            self.is_login = False
            self.logs.append(f"logged out at {datetime.now()}")
            UserProfile.user_count -= 1
        else :
            print("user is not logges in !! ")
    
    def update_email (self , new_email ) :
        if self.is_login :
            try:
                self.is_valid_email(new_email)
                self.email = new_email
                self.logs.append("email updated !!")
            except ValueError as v : 
                print(v) 
                self.logs.append(v)
        else :
            print("user is not logges in !! ")

    def change_password(self ,  new_password) :
        if self.is_login :
            self.password = new_password
            self.logs.append(" passsword changed !!")
        else :
            print("user is not logges in !! ")

    def show_logs (self) :
        if self.is_login :
            ##  instead of using for in list , we can do this :
            resault  = "\n".join(self.logs)
            print(resault)
        else :
            print("user is not logges in !! ")
    
    def display(self) :
        print(f"username : {self.username} \npassword :{self.password} \nemail : {self.email} \nstatus login : {self.is_login}")
        print("*"*10 , "logs :")
        self.show_logs()

    @classmethod
    def number_of_user (cls) :
        print(f"number of user is : {cls.user_count}")

    @staticmethod
    def is_valid_email (email) :
        if not email.endswith("@gmail.com") :
            raise ValueError ("invalid email !")




if __name__ == "__main__" :
    user1 = UserProfile("amirhossein" , "atslover" , "amir83@gmail.com" , 20 )
    user2 = UserProfile("amirhossein" , "atslover" , "amir83@gmail.com" , 20 )
    user1.login("amirhossein" , "atslover")
    # print(user1.is_login)
    # user1.logout()
    # print(user1.is_login)
    user1.update_email( "amirhosseinayoubi83@gmail.com")
    # print(user1.logs , user1.email)
    user1.change_password("atslover1989")
    # print(user1.password)
    """user1.show_logs()"""
    user1.display()

    """print(UserProfile.user_count)
    print(user1.user_count)
    print(user2.user_count)"""

    UserProfile.number_of_user()
    user1.number_of_user()


    

