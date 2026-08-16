car = False
bike = True

if car :
    print("🚗I want a car")
    print("Roar...Roar...Roar")
elif bike :
    print("🏍️ I want a bike")
    print("Vroom...Vroom...Vroom")
else:
    print("HERE you will get 🛺😁😂") 
    
# Example 2 
def house():
    good_credit = True
    price = 1000000
    if good_credit: 
                down_payment = price * 0.1
                print(f"Down payment amount is {down_payment}")
    else:
                down_payment = price * 0.2
                print(f"Down payment amount is {down_payment}")
house()