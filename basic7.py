import math

class Tan:
    def __init__(self):
        self.tann()

    def tann(self):
        print('Tan Operation')
        tind = int(input('enter a number, eg to calculate the tan of a number: '))
        tand = math.tan(tind)  #eval is inbuilt func for claculating mathematical problem
        print(f'\nResult of your expression is: {tand}')
