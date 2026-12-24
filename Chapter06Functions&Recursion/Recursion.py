# Recursion function
# def show(n) :
#     if(n == 0):
#         return 
#     print(n)
#     show(n-1)
# show(5)    #5 , 4 , 3 , 2 , Base case,1,  n-1



# def fact(n):
#     if(n == 1 or n == 0):
#         return  1 
#     return fact(n-1) * n
   
# print (fact(4))    


# def cal_sum(n):
#     if(n == 0 ):
#       return 0  
    
#     return cal_sum(n-1) + n
# sum = cal_sum(5)
# print(sum)

def print_list(list , index):
    if(index == len(list)):
        return
      print(list[index])
      print_list(list , index + 1)    

fruits = ["mango", "litchi1" , "apple" , "banana"]
print_list(fruits)




