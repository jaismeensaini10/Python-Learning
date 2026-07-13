# List is a collection which is ordered and changeable. Allows duplicate members. square brackets [] are used to define a list.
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