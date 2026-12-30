# class Student:
#     def __init__(self, name, marks):
#          self.name = name
#          self.marks = marks

#     def get_avg(self):
#         sum = 0
#         for val in self.marks:
#             sum += val
#         print("hi", self.name, "your avg score is:", sum/3)    

# s1 = Student("Tonny", [45,98,54])
# s1.get_avg()

# # we can change directly attribute name
# s1.name = "Nabeel Ahmad Orakzai"
# s1.get_avg()


# Practice Question No 2
class Account:
    def __init__(self, bal, acc):
        self.balance = bal
        self.account_no = acc

     # debit method
    def debit(self, amount):
        self.balance -= amount
        print("RS.",amount, "was Debited")
        print("Total Balance  =", self.get_balance())


     # credit method
    def credit(self, amount):
        self.balance += amount
        print("RS.",amount, "was credited")  
        print("Total Balance  =", self.get_balance())

    def  get_balance(self):
        return self.balance


acc1 = Account(20000, 12345)
acc1.debit(1000)
acc1.credit(700)
acc1.credit(5000)
# print(acc1.balance)
# print(acc1.account_no)



