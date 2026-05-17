Maths=int(input())
Science=int(input())
English=int(input())
if(Maths>=75 and Science>=75 and English>=75):
    print("Distinction")
elif(Maths>=35 and Science>=35 and English>=35):
    print("Pass")
else:
    print("Fail")