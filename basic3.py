

class BasicMath:
    def __init__(self):
        self.calculate()

    def calculate(self):
        print('Basic Maths Operations')
        exp = input('Enter maths expressin. eg 2 + 2: ')
        res = eval(exp)  #eval is inbuilt func for claculating mathematical problem
        print(f'\nResult of your expression is: {res}')

