class Student:
    def __init__(self, name, surname , password):
        self.name = name
        self.surname = surname
        self.__password = password

    def passInfo(self):
        return obj1.__password

obj1 = Student("kabir", "khanna" ,2300)

print(obj1.name , obj1.surname,)
print('Password as follows: ',obj1.passInfo())

