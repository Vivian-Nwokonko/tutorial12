import math

class Cosine:
    def __init__(self):
        self.cosin()

    def cosin(self):
        print('Cosine Operation')
        cosind = int(input('enter a number, eg to calculate the cosine of a number: '))
        ande = math.cos(cosind)  #eval is inbuilt func for claculating mathematical problem
        print(f'\nResult of your expression is: {ande}')
