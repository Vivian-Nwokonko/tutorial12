import math

class Sine:
    def __init__(self):
        self.sin()

    def sin(self):
        print('Sine Operation')
        sind = int(input('enter a number, eg to calculate the sine of a number: '))
        ans = math.sin(sind)  #eval is inbuilt func for claculating mathematical problem
        print(f'\nResult of your expression is: {ans}')
