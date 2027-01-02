# Inheritace Concept

# single level Inheritance

# class Car:
#     color ="black"
#     @staticmethod
#     def start():
#         print("Car Started....") #return none becuse  print function return anything 
        

#     @staticmethod
#     def stop(): 
#         print("Car Stopped...")

# class  ToyataCar(Car):
#     def __init__(self, name):
#         self.name = name

# car1 = ToyataCar("Fortuner")
# car2 = ToyataCar("Prius")

# # print(car1.color)
# print(car1.start())
# print(car2.start())

# Agar aap car ka name bhi print karna chahte hain toh @staticmethod remove karke self use karein.


# MultiLevel Inheritance
# class Car:

#     @staticmethod
#     def start():
#         print("Car started")

#     @staticmethod
#     def method():
#         print("Car Stopped")

# class ToyotaCar(Car):

#     def __init__(self, brand):
#         self.brand = brand

# class Fortuner(ToyotaCar):

#     def __init__(self, type):
#         self.type = type

# car1 = Fortuner("diesel")
# car1.start()


# Multiple Inheritance
# class A:
#     varA = "welcome to class A"

# class B:
#     varB = "welcome to class B"

# class C(A,B):
#     varC = "welcome to class C"

# C1 = C()

# print(C1.varC)
# print(C1.varB)
# print(C1.varA)            


# Super Method 
class Father:
    def show(self):
        print("This is parent class")

class Son(Father):
    def Display(self):
        super().show()

s1 = Son()
s1.Display()       




