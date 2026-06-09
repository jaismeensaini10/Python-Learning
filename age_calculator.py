# A simple calculator to track your coding age
print("--- Welcome to the AI Journey Calculator ---")

# 1. Take your current target year as input
target_year = 2027

# 2. Take your birth year from user input
birth_year_input = input("Enter the year you were born (e.g., 2005): ")

# 3. CRUCIAL: Convert text input into a whole number (integer)
birth_year = int(birth_year_input)

# 4. Calculate your age when you enter Thapar/NIT
future_age = target_year - birth_year

# 5. Output the result
print("In 2027, you will step into college at " + str(future_age) + " years old!")
print("You are fully set up. Let's make it count!")
