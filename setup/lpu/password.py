pin=2525
balance=250000
count=0

while True:
    if count== 3:
        break
    Enter_pin=int(input("enter your pin code: "))
    if pin==Enter_pin:
        print("Access Granted!")
        print("choose an option:\n1. Check Balance\n2. Deposit\n3. Withdraw")
    while True:
        option = int(input("enter the option"))

        if option== 1:
            print("Balance: ",balance)
        elif option==2:
            deposit = float(input("enter deposit amount: "))
            balance +=deposit
            print("New Balance: ",balance)
        elif option==3:
            withdraw = float(input("enter withdraw amount: "))
            if withdraw<=balance:
              balance-=withdraw
            print("New Balance: ",balance)
        else:
             print("insufficient balance to withdraw")
    else:
        print("invalid selection!!")
    break
else:
    print("wrong pin.Again!!")
count+=1
if count==3:
 print("Account Locked.Too many Attemps!!")
 





    
