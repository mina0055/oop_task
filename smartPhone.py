class phone :
    def __init__(self):
        self.__contacts = {}
    def add_contact(self , name , num):
        self.__contacts [name]  = num

    def remove_contact(self , name ):
        del self.__contacts [name]  
        
    def make_call(self) :
        calling_name = input("enter name : ")
        if calling_name in self.__contacts:
            print("calling")
        else :
            print ("the num is not exist")
        
class camera :
    def __init__(self):
        pass
    def take_pic(self):
        print("The picture was taken successfully")
        
class smartphone(phone , camera) :
    def __init__(self):
        self._phone__contacts = {}




# ________testing___________#

# samsung = smartphone()
# samsung.add_contact("Ahmed",1204565849)
# samsung.add_contact("Mohamed",1204565102)
# samsung.remove_contact("Mohamed")
# samsung.make_call()
# samsung.take_pic()