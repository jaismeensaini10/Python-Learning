# List is a collection which is ordered and changeable. Allows duplicate members. square brackets [] are used to define a list.
from sqlalchemy import exists


names = ["Alice", "Bob", "Charlie", "David", "Eve"]
print(names[3])

names = ["Alice", "Bob", "Charlie", "David", "Eve"]
print(names[-5:5]) # to include eve in the output we have to write 5 instead of 4 because the last index is not included in the output
print(names[-1])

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
num: list[int | str | list[int]] = [1, 2, 3, 4, 5, 6]
num.append(8)
# append() treats [9,10,11] as one single item.
num.append([9, 10, 11])
print(num)
# extend() takes the elements from [9,10,11] and adds them individually.
num.extend([9, 10, 11])
print(num)
num.insert(0, "jass")
num.remove(3)
# num.pop() # it removes the last item in the list and it also returns the removed item
removed_item = num.pop()
print(num)
print(f"Removed item: {removed_item}")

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


# sorted function is used to sort the list in ascending order by default. It returns a new sorted list without modifying the original list.
numbers = [5, 2, 9, 1, 5, 6]
sorted_numbers = sorted(numbers)
print(f"Original list: {numbers}")
print(f"Sorted list: {sorted_numbers}")
# we also perform min and max function to find the minimum and maximum number in the list
print(f"Minimum number: {min(numbers)}")
print(f"Maximum number: {max(numbers)}")
print(f"Sum of numbers: {sum(numbers)}")

# if you want to now the index of a particular item in the list then you can use index() method
fruits = ["apple", "banana", "cherry", "date"]
print(fruits.index("cherry"))  # Output: 2
print(fruits.index("mango"))  # Output: "ValueError: 'mango' is not in list" (if the item is not present in the list, it will raise a ValueError)
# if you just want a true & false value then you can use in operator
print("banana" in fruits)  # Output: True
print("mango" in fruits)  # Output: False

# now if we want index and value both then we can use enumerate() function
for index, value in enumerate(fruits, start=1):  # start=1 means the index will start from 1 instead of 0
    print(index, value)

# we can sepratethe list by using join() method which is used to join the elements of a list into a single string, with a specified separator between each element.
fruits_string = "- ".join(fruits)