#Q.5  CREATE AN ATM WITHDRAWAL PROGRAM THAT CHECKS BALANCE AND WITHDRAWAL AMOUNT.


balance = float(input("Enter Balance amount: "))
amount = float(input("Enter withdrawal amount: "))

if amount <= 0:
    print("invalid amount")

elif amount <= balance:
   balance = balance - amount 
   print("withdrawal successful")
   print("remaining balance",balance)


else:
   print("insufficient balance")
