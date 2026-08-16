# in AND operations both conditions must be true for the overall expression to be true. In OR operations, only one condition needs to be true for the overall expression to be true.
# in OR operations, if the first condition is true, the second condition is not evaluated (short-circuiting). In AND operations, if the first condition is false, the second condition is not evaluated.
# in NOT operations, the condition is negated. If the condition is true, it becomes false, and if it is false, it becomes true.
has_permission = True
has_license = False

if has_permission and has_license:
    print("You can drive the car.")
elif has_permission or has_license:
    print("You can drive the car, but be careful.")
    
if not has_permission:
    print("You do not have permission to drive the car.")
    
def experi():
    if len(name) < 3:
        print("Name is too short")
    elif len(name) > 50:
        print("Name is too long")
    else:
        print("Name is valid")
name = "jaismeen"
print(len(name))
experi()


def weight_converter():
    weight = float (input("Enter you weight in pounds:"))
    convert_to = str(input("Enter the unit you want to convert to (Kg or lbs):"))
    if convert_to == "Kg"or convert_to == "kg":
        converted_weight = weight * 0.453592
        print(f"Your weight in kilograms is: {converted_weight:.2f} Kg")
    elif convert_to =="lbs" or convert_to == "LBS":
        converted_weight = weight / 0.453592
        print(f"your weight in lbs is : {converted_weight:.2f} lbs  ")
    else:
        print("Invalid unit. please enter either 'Kg' or 'lbs'")
weight_converter()

    
    