class student:
    def __init__(self, name):
        self.name = name
        self.__marks = 0
        
    def get_marks(self):
        return self.__marks
    
    def set_marks(self, marks):
        if marks > 100 or marks < 0:
            print("Invalid marks")
        else:
            self.__marks = marks
            
    def display(self):
        print("Name: ", self.name)
        print("Marks: ", self.__marks)

s1 = student("Vansh")
s2 = student("Atharv")
s1.set_marks(95)
s1.display()

s2.display()
s2.set_marks(900)



