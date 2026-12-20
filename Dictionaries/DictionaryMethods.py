# Dictionary methods
# student =  {
#     "name" : "Rohan khan",
#     "subjects" : {
#         "phy" : 87,
#         "chy" : 65 ,
#         "maths" : 55
#     }
# }

# key method

# print(student.keys())
# # typecast
# print(len(student))
# print(list(student.keys()))

# Values Method
# print(student.values())
# print(list(student.values()))

# items Method
# print(student.items())
# print(list(student.items()))
# pairs = list(student.items())
# print(pairs[0])
# print(pairs[1])

# Get Method
student =  {
    "name" : "Rohan khan",
    "subjects" : {
        "phy" : 87,
        "chy" : 65 ,
        "maths" : 55
    }
}
# print("Before")
# print(student["name2"]) #they get in error #error
# print("after")

# print(student.get("name2"))  #they return none #no error using method ->None

# Update Method
new_dict = {"city" : "islamabad","age" :45 } 
student.update(new_dict)
print(student)