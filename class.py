# class A:
#     a=23
#     def m(self):
#         print("uncodemy")
#     def __init__(self,b):
#         print (b)    
      
# obj=A(22)
# print(obj.a)
# obj.m()
class car:
    wheel=4

    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
    def display_info(self):
        print(f"{self.brand}{self.model} has {self.wheel} wheels")
            
        
obj = car("BMW","M")
obj.display_info()
my_car=car("toyota ","corola")
my_car.display_info()