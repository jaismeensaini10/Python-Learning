# while loops : you put the value of the variable in the while loop and it will keep running until the condition is false.
i = 0
while i < 5:
    print(i)
    i +=1 #(here we will increment the value of i by 1 each time the loop runs, so that eventually the condition will become false and the loop will stop running.)
    print("The loop has ended.")
    
# * question 
def print_stars():
    a = 1
    while a <= 10:
        print('*' * (a))
        a +=1
        
print_stars()  

# guess the number game
import random
def game_guess():
    
    attempts = 5
    number_to_guess = random.randint(1,50)
    while attempts >0:

        guessed_number = int(input("Guess a number between 1 and 50:"))
        
        if guessed_number > 50 or guessed_number <1:
            print("Invalid input. Please enter a number between 1 and 50.")
            continue
        elif guessed_number == number_to_guess:
                print("Congratulations! You guessed the correct number.")
                break
        elif guessed_number < number_to_guess:
                print("Too low! Try again.")
        elif guessed_number > number_to_guess:
                print("Too high! Try again.")
        attempts -= 1
    if attempts > 0:
        print(f"You guessed the correct number {number_to_guess} with {attempts} attempts left.")
    else:
        print(f"Sorry, you've run out of attempts. The correct number was {number_to_guess}.")
game_guess()

# car game to practice 
guide = str(input("Type what you want to do: ")).lower()
if guide == 'start':
    print("car started 🚗💨💨💨brum brum...")
elif guide == 'stop':
    print("car stoppppp 🤚🏻🛑")
elif guide == 'quit':
    print("you have exited the game. thank you for playing 😁😭✨")
elif guide =='help':
    print("start = to start the car \n stope = to stop the car \n quit = to exit the game")
else:
    print("Invalid input. Please type 'start', 'stop', 'quit', or 'help'.")
    
# for loop 
    # Range function : it is used to generate a sequence of numbers, which can be used in a for loop to iterate over a specific range of values.
    #Range(start, stop, step) # start : the starting value of the sequence (inclusive), stop : the ending value of the sequence (exclusive), step : the increment between each value in the sequence.
def range_fun():
    
    for i in range(10,101,10):
        print(i)
range_fun()

price = [10,20,30,40,50]
total = 0
for item in price:
    total += item
print(f"Total: {total}")

# Nested Loops : it is loop inside another loop. The inner loop will run completely for each iteration of the outer loop.
for i in range(4):
    for j in range(3):
        print(f"i = {i}, j = {j}")
        # here first outer loop will start then inner loop and the inner will keep going until it finish once it's finish the outer loop will start again 

    # example
def count():
    number = [2,4,8,12,16]
    for x_count in number:
        output = ''
        for count in range(x_count):
            output += 'x'
        print(output)
count()

def count2():
    number = [1,2,3,4,5]
    for x_count in number:
        output = ''
        for count in range(x_count):
            output += 'x'
        print(output)
count2()
        