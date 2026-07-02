 # Setup for password and hint
print("Secure yourself 🛡️🛡️")  
print("🔑Setup your password") 
new_password = input("\nSet your password : ") 
confirm_password = input("Confirm your password : ") 
hint = input("\nEnter the hint if you forget your password : ")
password = 0
if new_password == confirm_password:
    print("Password Saved Successfully")
    password = new_password
else:
    print("Wrong Password")
    
        
 # Login and password check
print('\nYour password hint is ', hint)
print("Your got only 3 attempts")
attempts = 3
while attempts > 0:
    w_password = input("\nEnter your password : ")
    if w_password == password :
        print("Correct password")
        print("\nEnjoy-- all yours 🫣")
        break
    else:
        attempts = attempts - 1
        print("Wrong password", "You left with", attempts, "more") 
        
        if attempts == 0:
            print("your account is locked")
            print("Click Forget password")
            


    ##### #### ### ## #       
          
   # warehourinventory  BOGO offer
print("  ---deBritivo studios IdentitY drope---")          
print("    --LIMITED OFFER - BUY 1 GET 1 FREE--")
print("  -Hurry take yours, STOCKS are getting low-")

available_shirts = 50
buy_quantity = int(input("\nHow many pieces you want to buy : "))
offer = buy_quantity * 2
#print(offer)
stocks = available_shirts - offer
for stock in range(stocks, -1, -1):
    print("Stocks left are", stock)
    if stock == 10:
        print("Stocks are getting low 🟡")
    if stock == 0:
        print("Drope is All Sell")
        print("Signup for waiting list")