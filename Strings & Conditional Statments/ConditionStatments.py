# # conditional statments
# age = 22
# if(age >= 18 ):
#     print("can vote and apply for license")
    

# # if and elif statments


# # light = "brown"
#     light = "green"
#     if(light == "red"):
#       print("stop")  #indentation is necessary in python
#     elif(light == "green"):
#        print("go")
#     elif(light == "yellow"):
#        print("look")

#     else:
#         print("light is broken")  

#     #    print("end of code")


# # Grade Questions For Practice
# marks = int(input("enter student marks  : "))
# # marks = 74

# if(marks >= 90):
#     grade = "A"
# elif(marks >= 80 and marks < 90):
#     grade = "B"
# elif(marks >= 70 and marks < 80 ):
#     grade = "C"  
# else:
#     grade = "D"

# print("grade of the student is : " , grade)


# Nesting 
# age = 34

# if(age >= 18):
#     if(age >= 80):
#         print("Cannot Drive")
#     else:
#         print("Can Drive")
# else:
#     print("Cannot Drive")       


    # practice questions
# num = int (input("enter number : "))
#     # rem = num % 2 
# if(num % 2 == 0):
#         print("Even Number")
# else:
#         print("Odd Number")


#  question No :2 
a = int (input("enter 1st number : "))
b = int (input("enter 2nd number : "))
c = int (input("enter 3rd number : "))
d = int (input("enter 4th number : "))

if(a >= b and a >= c and a >= d):
    print("first number is largest" , a)
elif(b >= a and b >= c and b >= d):
    print("second  number is largest : " , b)
elif(c >=a and c >= b and c >=d ):
    print("third is largest", c)
else:
    print("fourth is largest", d)


# question 3 
# x  = int (input ("enter number"))
# if(x % 7 == 0):
#     print("multiple of 7")
# elif(x % 5 == 0):
#     print("multiple by 5")
# else:
#     print("not a multiple")   
    