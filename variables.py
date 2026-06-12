# variable is a container for storing data values
price = 10 #10 is a integer 
price = 20 
print(price) # here the price value will be 20 because code is readed top to bottom becoz of that the price value is updated to 20 and the previous value is lost

rating = 4.9 # 4.9 is a float value 
is_published = True # true is a boolean value now it is a case senstive language so it should be capital T and F
name = "Jaismeen Kaur" # this is a string value because it is in double quotes

# Exercise 1
name = "Jaismeen Kaur"
age = 20
is_new = True

#getting input from user
def greet_user(): 
    name = input("What is your name? ") # this will take input from user and it will be in string format
    print("Hello, " + name + "!") # this will print the name entered by the user

# Exercise 2
def greet_user2():
    name = input("what is your name?")
    color = input("what is your favourite color?")
    print(name + " likes " + color)

#Exercise 3
def calculate_age():
    birth_year = int(input("Birth Year:"))
    age = 2026 - birth_year
    print(age)
    
#calculate_age()

#Exercise 4
def weight_converter():
    weight_lbs = float(input("Weight in lbs: "))
    weight_kg = weight_lbs * 0.45
    print("Weight in kg: " + str(weight_kg)) # we use str insted of string because str is a built in function in python that converts the value to string format
#weight_converter()

def weight_converter2():
    weight_kg = float(input("Weight in kg: "))
    weight_lbs = weight_kg / 0.45
    print("Weight in lbs: " + str(weight_lbs)) # we use str insted of string because str is a built in function in python that converts the value to string format
weight_converter2()