class Person:
    def __init__(self,lname, fname):
        self.lastname=lname
        self.firstname=fname
    def printname(self):
        print(self.firstname,self.lastname)
class Student(Person):
 def __init__(self,lname, fname,year):
    super().__init__(fname,lname)
    self.graduationyear=year
x=Student('great','kaveenesh',2025)
x.printname()
print(x.graduationyear)