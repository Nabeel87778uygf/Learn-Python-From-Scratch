# class Student:
#     name = "karan"

# s1 = Student()
# print(s1.name)    

# s2 = Student()
# print(s2.name)



# class Car:
#     color = "blue"
#     model = "Tesla"

# car1 = Car()
# print(car1.color)
# print(car1.model)


# Constructor
# class Student:

#     name = "karan"

#     def __init__(self, name, marks):

#         self.name = name
#         self.marks = marks

#         print("creating new student")


# s1 = Student("Nabeel", 44)
# print(s1.name, s1.marks)

# s2 = Student("Waqas khan", 33)
# print(s2.name, s2.marks)




# class Student:
#     college_name = "ABC College"
#     name = "anonymous"  #class attribute
# #    default constructor
#     def __init__(self):
#         print("adding new student in database..")

# # parameterized constructor
#     def __init__(self, name, marks):

#         self.name = name   #obj attr > class attr
#         self.marks = marks

#         print("creating new student")


# s1 = Student("Nabeel", 44)
# print(s1.name, s1.marks)

# s2 = Student("Waqas khan", 33)
# print(s2.name, s2.marks)

# print(Student.college_name)



# Methods in OOP
# class Student:
#     college_name = "ABC COllege"

#     def __init__(self, name , marks):
#         self.name  = name
#         self.marks = marks


#     def welcome(self):
#         print("welcome students", self.name)

#     def get_marks(self):
#         return self.marks    
        

# St1 = Student("Yousaf" , 67)
# St1.welcome()
# print(St1.get_marks())




class Student:
    def __init__(self, name, marks):
         self.name = name
         self.marks = marks

    
    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print("hi", self.name, "your avg score is:", sum/3) 

    @staticmethod
    def welcome():
        print("Welcome to ABC College!")       

s1 = Student("Tonny", [45,98,54])
s1.get_avg()

# we can change directly attribute name
s1.name = "Nabeel Ahmad Orakzai"
s1.get_avg()
