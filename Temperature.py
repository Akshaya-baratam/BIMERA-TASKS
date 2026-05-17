Low=0
High=40
temperature=int(input())
if(temperature<Low or temperature>High):
    print("Extreme low or high")
else:
    print("Normal")