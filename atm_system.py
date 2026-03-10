# task
# Withdraw money from bank ,Balance in bank should not be less than 1000.
# User account will be block for an hour if user put pin three times wrong
import time
class BalanceExceptionErorr(Exception):
    pass
class AttemptExceptionErorr(Exception):
    pass

attempts=1 # Moved to global scope

def withdraw():
    global attempts         # withdraw function
    saved_pin=1234      # hard coded
    balance=10000       # hardcoded
    pin=int(input("Enter your pin : "))     # user input for pin
    if pin==saved_pin:
        try:
            amt=float(input("Enter amount to withdraw: "))
            temp_balance=balance-amt
            if temp_balance<1000:
                raise BalanceExceptionErorr("Insufficient balance")
            balance=balance-amt
            print('Remained balance is:',balance)
        except Exception as var:
            print(var)
    else: # Incorrect PIN
        attempts += 1 # Increment attempt counter immediately

        if attempts == 4: # Check if limit reached (4th attempt)
            try:
                raise AttemptExceptionErorr("Too many attempts, your account is blocked for an hour")
            except AttemptExceptionErorr as var: # Catch the specific exception
                print(var)
                time.sleep(10) # Simulate block for 10 seconds for testing (changed from 3600)
            return # Exit after blocking
        
        # If attempts < 4, then ask if they want to continue
        ans = input(f"Wrong PIN. Do you want to continue (y/n)? (Attempt {attempts}/3): ")
        if ans.lower() == 'y':
            withdraw() # Recurse for another attempt
        else:
            print("Thankyou !")
            return # User chose not to continue (before reaching 4 attempts)
withdraw()
