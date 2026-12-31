class BankAccount:

    def __init__(self , balance = 0):

        self.__balance = balance

    def deposit(self , amount ):


        if ( amount > 0 ):
            self.__balance += amount
            print( f"your diposit amount: {amount:.2f}")
        else:
            print("Diposit amount Must be Positive")
    
    def Witdraw ( self , amount ):

        if ( amount > 0 ):

            if ( amount <= self.__balance ):

                self.__balance -= amount
                print( f"Witdraw amount is :{amount:.2f}")
            else:
                print("Insufficient balance.")
        else:
            print( "Withdrawal amount must be positive.")

    def Get_balance (self ):

        return self.__balance
    

account = BankAccount(200)

account.deposit(50)
account.Witdraw(300)

print( f"your current balance is: {account.Get_balance()}")

account.Witdraw(29)


