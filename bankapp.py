import random
from time import sleep

class BankApp:
    def __init__(self):
        self.accounts = {}
        self.mainMenu()

    def generate(self):
        acctNum = ''
        for x in range(11):
            acctNum += str(random.randint(0,9))
        return acctNum
    
    def reg(self):
        print('\nCustomers Registration....')
        name = input('Enter full name: ')
        address = input('Enter Address: ')
        phone = input('Enter phone number')
        acctNum = self.generate()
        bal = input('input a deposit: ')
        while bal.isalpha():
            print('Invalid deposit')
            bal = input('input a Deposit: ')
        bal = int(bal)
        userName = input('Enter user name: ')

        self.accounts[acctNum] = {
            'name' : name, 'address' : address, 'phone' : phone, 'acctNum' : acctNum, 'balance' : bal, 'username' : userName
                            }
        print('Processing...')
        sleep(2)
        print('Accounts created succesfully, see details')
        print(self.accounts[acctNum])

        user = input('Enter 1 to register again or anything to go back')
        if user == '1':
            sleep(1)
            self.reg()
        else:
            sleep(1)
            self.mainMenu()



    def login(self):
        print('\n Account Access')

        if len(self.accounts) == 0:
            print('Redirecting')
            sleep(2)
            self.reg()

        for x in range(3):
            actnum = input('Enter account number: ')
            uName = input('eneter account username:')
            print('pRocessing....')


            if actnum in self.accounts and self.accounts[actnum]['username'] == uName:
                print('Login succesful')
                sleep(1)
                self.dashboard(actnum)
            else:
                print('invalid details')
            
        print('Error processing request')
        sleep(2)
        self.mainMenu()

    def dashboard(self, actNum):
        print('\n Account Dashboard')
        user = input('1. check balance 2. deposit 3. withdraw 4. transfer 5. quit')
        if user == '1':
            print('processing....')
            sleep(2)
            self.checkBalance(actNum)
        elif user == '2':
            print('processing...')
            sleep(2)
            self.deposit(actNum)
        elif user == '3':
            print('processing...')
            sleep(2)
            self.withdraw(actNum)
        elif user == '4':
            print('processing...')
            sleep(2)
            self.transfer(actNum)
        elif user == '5':
            print('processing...')
            sleep(2)
            self.mainMenu(actNum)
        else:
            print('invalid selection')
            sleep(2)
            self.dashboard(actNum)
    
    def checkBalance(self, actNum):
        print('\n User Balance')
        print('processing....')
        print(f'Account balance: {self.accounts[actNum]['balance']}')
        sleep(1)
        self.dashboard(actNum)

    def deposit(self, actNum):
        print('\n User deposit')
        bal = self.accounts[actNum]['balance']
        amt = input('Enter deposit amount (greater than 500):')
        while amt.isalpha():
            print('invalid input')
            amt = input('eneter deposit amount (greter than 500): ')
        amt = int(amt)

        if amt < 500:
            print('amt is less than minimum deposit')
            sleep(1)
            self.deposit(actNum)

        print('processing....')
        sleep(1)
        bal += amt
        self.accounts[actNum]['balance'] = bal
        print('deposit succesful')
        sleep(2)
        self.dashboard(actNum)


    def withdraw(self, actNum):
        print('\nUser witdraw')
        bal = self.accounts[actNum]['balance']
        amt = input('Enter withdrawal amount: ')
        while amt.isalpha():
            print('invalid input')
            amt = input('Enter withdrawal amount: ')
        amt = int(amt)

        if amt > bal:
            print('insufficient funds')
            sleep(1)
            self.withdraw(actNum)

        print('Processing....')
        sleep(1)
        bal -= amt
        self.accounts[actNum]['balance'] = bal
        print('withdrawal succesful')
        sleep(2)
        self.dashboard(actNum)

    def transfer(self, actNum):
        print('\n Transfer Funds')
        bal = self.accounts[actNum]['balance']
        receiver = input('Enter receiver account number: ')
        if receiver not in self.accounts:
            print('invalid account number')
            sleep(1)
            self.transfer(actNum)

        receiverBal = self.accounts[receiver]['balance']
        amt = input('Enter amount to transfer: ')
        while amt.isalpha():
            print('invalid amount')
            amt = input('enter amount to transfer')
            amt = int(amt)

        if amt > bal:
            print('insufficient funds')
            sleep(1)
            self.dashboard(actNum)

        print('PROCESSING....')
        sleep(1)
        bal -= amt
        receiverBal += amt
        self.accounts[actNum]['balance'] = bal
        self.accounts[receiver]['balance'] = receiverBal
        print('Transfer succesful')
        sleep(2)
        self.dashboard(actNum)


    def mainMenu(self):
        print('\n Python banking sysytem')
        user = input('1. to register 2 to login 3 to quit')
        if user == '1':
            print('processing...')
            sleep(2)
            self.reg()
        elif user == '2':
            print('processing....')
            sleep(2)
            self.login()
        elif user == '3':
            print('Mis manage your funds with us naa')
            quit()
        else:
            print('invalid entry')
            sleep(2)
            self.mainMenu()


app = BankApp()

            
            
            

