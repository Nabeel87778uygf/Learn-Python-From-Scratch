# with open ("practice.txt", "w") as f:
# #     f.write("hi everyone we are learning File I/O/n")
#     f.write("using java.\n like programming in java")


# with open ("practice.txt", "r") as f:
#     data = f.read()

# new_data = data.replace("java", "Python")    
# print(new_data)

# with open ("practice.txt", "w") as f:
#      f.write(new_data)


word = "learning"
with open ("practice.txt", "r") as  f :
    data = f.read()
    if(data.find(word) != -1):
        print("Found")
    else:
        print("not found")    

