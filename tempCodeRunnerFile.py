numbers =[1,22,9,54,30,30]
largest = numbers[0]
for i in numbers:
    if i> largest:
        largest = i
print(f"Largest number in the list is:{largest}")