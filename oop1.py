#django is a python framework that helps web developer build backend database
#django makes use of the database called ORACLE

#Objected oriented programming OOP:
#OOP consists of:

#POLYMORPHISM, encapsulation, inheritance and abstract ==used in making an already 
# existing function to


#polymorphism is when a function can be made to work in another way from its original executed code



#OOP deals with classes

#CLASSES
#classes are used for:
#classes helps to hold functions to a designated project
#it turn local variables into global variables
#it helps in structuring a code

#first you introduce the class  name and the object 


class Game: #Game is a class
    name = 'Pope'  #name is an object
    course = 'python'

    def walk(self): #the parameter SELF  helps to initialise the code
        print('move from one place to anothetr')

    def talk(self):
        print('speak with your mouth')

    def read(self):
        print('read a book')


one = Game() #this is how to assign a variable name to the class. THE VARIABLE NAME IS ONE
one.walk() #WILL print whats in the def walk
print(one.name) #will print whats embedded in the name variable
one.talk()
one.read()
print(one.course)

#the self parameter helps to connect all the functions inside a class
#the self parameters helps to call a local variable to a global variable


#THE INIT IN OOP

class Microwave:
    def __init__(self):  #init func helps to execute the code, how you want it to be executed
        self.brand = 'Hisense'
        self.mColor = 'black'
        print('begins class execution')
        self.start()  #1. you are sayingthe code should start running from *def start* 

    def name(self):
        print(f'name of microwave brand {self.brand}')
        self.color() #3. then after def name has executed, def color should run

    def color(self):
        print(f'color of microwave brand {self.mColor}')

    def start(self):
        print('microwave turns up....')
        self.name() #2. then *def name is beneath def start. this will be the second line of code to execute

mic = Microwave()


#POLYMORPHISM ; 
# THE IDEA of passing different values inside a given varaible name
#the examples below, we assign two parameters MAKE and MODEL into variable names self.new
#and self.make RESPECTIVELY so that when we pass these varaibles anywhere we can change
# the values through the parameters.
#remember that anytime you want to reuse a function or parameter, you have to store it
#  inside a variable
#RECALL THAT self IS AN INBUILT PARAMETER FOR INITIALISING OOP


class Vehicle():
    def __init__(self, make, model):
        self.new = make #this is us, storing the parameter MAKE into a variable name..self.new
        self.mon = model#this is us, storing the parameter MODEL into a variable name..self.mon


    def moves(self):
        print('moves along ...')

    def getMakeModel(self):
        print(f'i am a {self.new} {self.mon}')    

car = Vehicle('Tesla', 'Model 3')   
car.getMakeModel()
car.moves()

#THIS IS polymorphism, making a code run with differnet values, so here we assign the variable name
#CAR to a new variable name YOURCAR, so that we can change the parameters within it
#the newly emebedded parameters are CORROLLA  FOR SELF.NEW and MODEL 20224 for SELF.MON
#  
yourCar = Vehicle('Corrola', 'Model 2024') 
yourCar.getMakeModel()
yourCar.moves()


#INHERITANCE
#the ability to make func written in one parent class , to then run it inside another class
#IN THE previous example above we have a class VEHICLE and then we will embedd CLASS VEHICLE 
#into CLASS AIRPLANE but as a PARANETER

class Airplane(Vehicle): #the VEHICLE you inputed is a class, and its like a parameter insisde the new class
    def moon(self):
        print('flies along..')

iran = Airplane('Oil' , 'Warships') #since it inherited VEHICLE class and vehicle
#class has two parameters, so we have to embedd two parameters inside it
iran.getMakeModel() #getmakemodel is a func in Vehicle class
iran.moon() #.moon is the function inside Airplane



#same protocol that happened above will still effect itself in the example below

class Truck(Vehicle):
    def line(self):
        print('rumbles along...')


mack = Truck('Mack', 'Model 2026')
mack.getMakeModel()
mack.line()


#in the code below, we didnt assign any def function beneath the class Cart
#we just placed the PASS function. 

class Cart(Vehicle): #this line of code behaves exactly like the VEHICLE CLASS
    pass #PASS means,run the code

shop = Cart('Pringles', 'Juice')
shop.getMakeModel() 
shop.moves()



#ABSTRACT
#ability to write differnt classes and functions in  different python files
#JUST AS you will see in basic3.py to basic7.py
#they are different python files


#ENCAPSULATION
#ability to make these differnt python files to run all at thesame time in one file when we call it
#and then we have our file oop2.py in which we  called on basic3.py to basic7.py files and the
#codes embedded in basic3.py to basic7.py all ran in oop2.py