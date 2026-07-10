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
    while attempts > 0:
        guessed_number = int(input("Guess a number between 1 and 50:"))
        
        if guessed_number == number_to_guess:
                print("Congratulations! You guessed the correct number.")
        elif guessed_number < number_to_guess:
                print("Too low! Try again.")
        elif guessed_number > number_to_guess:
                print("Too high! Try again.")   
        else:
                print("Invalid input. Please enter a number between 1 and 50.")
    attempts -= 1
    
    if attempts > 0:
            guessed_number = int(input(f"You have {attempts} attempts left. Guess again:"))
            if attempts == 0 and guessed_number != number_to_guess:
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