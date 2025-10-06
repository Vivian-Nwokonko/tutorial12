import math

class Squares:
    def __init__(self):
        self.squared()

    def squared(self):
        print('Squares Operation')
        ext = int(input('enter a number, eg to calculate the square of a number: '))
        rest = pow(ext, 2)  #eval is inbuilt func for claculating mathematical problem
        print(f'\nResult of your expression is: {rest}')
