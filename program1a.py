ac_balance=float(input("ENTER BALANCE"))
i=0
while(i<5):
    card_no=input("ENTEWR CARD NUMBER : ")
    #card_no='123456789012'
    i+=1
    if (len(card_no)!=12 or not(card_no.isnumeric()))  :
        print("CARD NUMBER IS NOT VALID")   
        continue
    else:
        print("CARD VALID")
        break
SYSPIN='1234'
i=3
for i in range(0,3):
    usrpin=input("ENTEWR USER PIN : ")
    if (usrpin != SYSPIN) :
        print("PIN IS NOT VALID")
        print(f"{i} attempts remain")
        if(1==0):
            print("LOGIN FAILED.CARD BLOCKED")
            print(f"{'':*<5}PRINTING RECIEPT{'':*>5}")          
            print(f"{'':*<5}TRANSACTION FAILED{'':*>5}")
            print(f"CARD NO : {'':X<4}-{'':X<4}-{card_no[8:12]}")
        continue
    else:
        print("LOGIN SUCCERSSFULL")
        break
k=0
while(k<3):
    withdraw_amt=float(input(f"{'':*<5}ENTER THE AMOUNT TO DRAW{'':*>5}"))
    k+=1
    if (withdraw_amt>ac_balance) or (ac_balance<0):
        if (ac_balance<=0):
           print("BALANCE INSUFFICIENT")
           print(f"{'':*<5}PRINTING RECIEPT{'':*>5}")          
           print(f"{'':*<5}TRANSACTION FAILED T=DUE TO NO BALANCE{'':*>5}")
           print(f"CARD NO : {'':X<4}-{'':X<4}-{card_no[8:12]}")
           exit()
        elif (withdraw_amt>ac_balance):
            print("INSUFFICIENT ACCOUNT BALANCE,PLEASE ENTER THE AMOUNT U COULD WITHDRAW FROM BALANCE AC")
        continue
    else :
        print(f"AMOUNT WITHDRAWN : {withdraw_amt:.2f}")
        ac_balance-=withdraw_amt
        print(f"REMAINING BALANCE :{ac_balance}")
        break


print(f"{'':*<5}PRINTING RECIEPT{'':*>5}")          
print(f"{'':*<5}TRANSACTION SUCCESSFULL{'':*>5}")
print(f"CARD NO : {'':X<4}-{'':X<4}-{card_no[8:12]}")          


