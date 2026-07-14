# List is a collection which is ordered and changeable. Allows duplicate members. square brackets [] are used to define a list.
from sqlalchemy import exists


names = ["Alice", "Bob", "Charlie", "David", "Eve"]
print(names[3])

names = ["Alice", "Bob", "Charlie", "David", "Eve"]
print(names[-5:5])

# exercise to find a largest number in the list 
numbers =[1,22,9,54,30,30]
largest = numbers[0]
for i in numbers:
    if i> largest:
        largest = i
print(f"Largest number in the list is:{largest}")

# 2D List 
# in this there is a matrix with list of lists means list under list
matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
    ]
print(matrix[0][2])
matrix[0][2] = 20
print(matrix[0][2])
for row in matrix:
    for item in row:
        print(item)


# List Methods (you can check the things which can be used by typing . and a list of methods will be shown)
num = [1,2,3,4,5,6]
num.append(8)
num.insert(0,9)
num.remove(3)
#num.pop() # it removes the last item in the list 
print(num)

# Remove duplicate in a list 
fruits = ["apple", "banana", "cherry", "apple", "banana"]
for fruit in fruits:
    if fruits.count(fruit)>1:
        fruits.remove(fruit)
print(fruits)

# now using set method to remove duplicate:
colors = ["red", "blue", "green", "red", "yellow", "blue"]
unique_colors = list(set(colors))
print(unique_colors)
#Python reads the list one element at a time.

#  Element    Read	  Set After Reading
""""red"	{"red"}
"blue"	{"red", "blue"}
"green"	{"red", "blue", "green"}
"red"	Already exists → Ignore
"yellow"	{"red", "blue", "green", "yellow"}
"blue"	Already exists → Ignore """

# by adding the numbers in other list 
numbers1 = [1, 2, 3,3,2,7,8,7]
numbers2 =[]
for number in numbers1:
    if number not in numbers2:
        numbers2.append(number)
print(numbers2)