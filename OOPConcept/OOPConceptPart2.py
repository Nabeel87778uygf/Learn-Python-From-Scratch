# class Student:
#     def __init__(self,name):
#         self.name = name


# s1 = Student("khanzeb")
# print(s1.name)
# del(s1)



# class Student:
#     def __init__(self, name):
#         self.name = name

# s1 = Student("khanzeb")

# del s1.name

# print(s1.name)


# class Student:
#     def __init__(self, name):
#         self.name = name

# S1 = Student("youasf")
# print(S1.name)        



# class Account:
#     def __init__(self, acc_No, acc_Pass):

#         self.acc_No = acc_No
#         self.__acc_Pass = acc_Pass # now it private attribute =>private access

#     def  reset_Pass(self):
#         # print(self.__acc_Pass)   #it is possible in that case # aur yee nonePython mein agar function ya method kuch return nahi karta, 
#         # toh Python automatically None return karta hai.Isliye outer print() us None ko bhi print kar deta hai.

#          return self.__acc_Pass

# account1 = Account("767688", "ABCD") 
# print(account1.acc_No)
# # print(account1.acc_Pass)   #publlic available =>Not a good Practice
# print(account1.reset_Pass())


class Person:
    __name = "anonymous"

    def __hello(self):
        print("Hello Person!")

    def welcome(self):
    self.__hello()    


p1 = Person()
# print(p1.__hello())        
print(p1.welcome())