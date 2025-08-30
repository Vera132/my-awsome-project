# class Person:
#     def __init__ (self,fname,lname,age): #constructor
#         self.firstname = fname      #atrribute
#         self.lastname = lname
#         self.myage = age

#     def printDetails(self):
#         print(f"My name is {self.firstname} {self.lastname} and I'm {self.myage} years old.")#function

# veraobj = Person("Vera","Boahemaa", 27)
# veraobj.printDetails()      

# Inheritance is one of the object in 
# The class from which you inherit is called the parent class 


# class Student(Person):
#     pass
# adobj = Student("Adwoa","Kpeglo",18)
# adobj.printDetails()      




# class Person:
#    def __init__(self,fname,lname,age):
#         self.firstname=fname
#         self.lastname=lname
#         self.myage=age    
#     def printdetails(self):
#         print(f"my name is{self.firstname} {self.lastname}and i'm{self.myage}")
# enimilobj=person("enimil",12)
# enimilobj.printdetails

# class student(person):
#     pass
# enimilobj=student("enimil","ama",12)
# enimilobj.printdetails()



class Vehicle:
    def move(self):
        print("This vehicle can move.")

    def type(self):
        print("It is an electric car.")

class Car(Vehicle):
    def move(self):
        print("The car drives on the road.")

    def type(self):
        print("The car uses gas.")    

class Bicycle(Vehicle):
    def move(self):
        print("The bicycle padels on the road")

    def type(self):
        print("It is a metal bike")            

class Airplane(Vehicle):
    def move(self):
        print("The airplane flies in the sky.")  

    def type(self):
        print("It is a metal plane.")    

class Bus(Vehicle):
    def move(self):
        print("The bus carries many passengers.")

    def type(self):
        print("The bus uses fuel.")    



def main():
    my_vehicle =Vehicle()
    my_car = Car()
    my_bike = Bicycle()
    my_plane = Airplane()
    my_bus = Bus()

    print("Here is info about vehicle.")
    show_vehicle_info(my_vehicle)
    print()


    print("Here is info about car.")
    show_vehicle_info(my_car)
    print()

    print("Here is info about bike.")
    show_vehicle_info(my_bike)
    print()


    print("Here is info about plane.")
    show_vehicle_info(my_plane)
    print()

    print("Here is info about bus.")
    show_vehicle_info(my_bus)
    print()

def show_vehicle_info(creature):
    creature.move()
    creature.type()

main()    





# vehicle_list = [car,bike , plane,bus]

# test_drive(vehicle_list)

# car.move()
# bike.move()