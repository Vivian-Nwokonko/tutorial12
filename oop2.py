#ABSTRACT AND ENCAPSULATION
#here we called/ imported basic3.py into the oop2.py and made use of the information stored in
#basic3.py to solve problems in oop2.py

import basic3 as basic3OOP
import basic4 as basic4OOP
import basic5 as basic5OOP
import basic6 as basic6OOP
import basic7 as basic7OOP


class Calculator():
    def __init__(self):
        self.start()

    def start(self):
        print('OOP calculator')
        user = input('Enter 1. Basic Maths 2. Squares 3. Sine 4. Cosine 5. Tan: ')
        if user == '1':
            basic3OOP.BasicMath()
        elif user == '2':
            basic4OOP.Squares()
        elif user == '3':
            basic5OOP.Sine()
        elif user == '4':
            basic6OOP.Cosine()
        elif user == '5':
            basic7OOP.Tan()
        else:
            print('invalid input')
            self.start()

call = Calculator()
