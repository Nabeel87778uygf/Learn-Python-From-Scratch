# these are built in function in python 
# print("apna college hai", end =" $ ") #sep = " "
# print("Nabeel Ahmad orakzai")   #"end = "\n"

# range()
# len()
# type()
# print

# user defined function:jo user lektha hai


# default parameters
# def cal_prod(a =2 , b = 4):
#     print(a * b)
#     return a * b

# # cal_prod(2,3)   
# cal_prod() 


#practice questions 

# cities = ["hangu","peshawar", "kohat","karak","bannu"]
# heroes = ["khan","jaru","nabeel","tanoo"]

# def print_len(list):
#     print(len(list))

# print_len(cities)
# print_len(heroes)


# q2
# cities = ["hangu","peshawar", "kohat","karak","bannu"]
# heroes = ["khan","jaru","nabeel","tanoo"]

# print(heroes[0] , end =" ")
# print(heroes[1], end = " ")

# def print_len(list):
#     print(len(list))

# def print_list(list):
#     for item in list :
#       print(item , end = " ")     
# print_list(heroes)      
# print_list(cities)


# n = 5
# fact = 1
# for i in range(1, n+1):
#     fact *=i
# print(fact)  


# n = 5
# def cal_fac(n) :
#     fact = 1 
#     for i in range(1 , n+1):
#         fact *= i
#     print(fact)
# cal_fac(4)  
# result = cal_fac(4)
# print(result)    #return none kyunke function nai koi value return nahi ki


# def cal_fac(n):
#     fact = 1

#     for i in range(1, n+1):
#         fact *= i

#     return fact

# result = cal_fac(4)
# print(result)


def converter(usd_val):
    pkr_val = usd_val * 275
    print(usd_val, "USD =" , pkr_val , "INR")

converter(5)



