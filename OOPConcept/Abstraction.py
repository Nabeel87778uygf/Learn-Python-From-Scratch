# Abstraction
# Hide unnecessary details of a class # Show essential details only


class Car:
    def __init__(self):
    self.acc = False
    self.brk = False
    self.clutch = False

    def start(self):
        self.clutch = True
        self.acc = True
        print("Car Started...")    

Car1 = Car(self)
Car1.start()


