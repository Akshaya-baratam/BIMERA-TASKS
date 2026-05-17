temperature = float(input("Enter temperature: "))
safe_condition = temperature >= 18 and temperature <= 35
if (not safe_condition):
    print("Temperature is not safe")
else:
    print("Temperature is safe")