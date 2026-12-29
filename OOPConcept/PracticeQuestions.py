class Student:
    def __init__(self, name, marks):
         self.name = name
         self.marks = marks

    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print("hi", self.name, "your avg score is:", sum/3)    

s1 = Student("Tonny", [45,98,54])
s1.get_avg()

# we can change directly attribute name
s1.name = "Nabeel Ahmad Orakzai"
s1.get_avg()
