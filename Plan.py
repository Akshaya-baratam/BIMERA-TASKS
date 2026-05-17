Amount=int(input("Enter amount: "))
Coupon=input("Coupon: ")
Premium=input("Premium: ")
if(Amount>10000 and Coupon=="yes" and Premium=="yes"):
    print("Maximum Discount")
elif(Amount>5000 and Coupon=="yes"):
    print("Medium Discount")
else:
    print("No Discount")