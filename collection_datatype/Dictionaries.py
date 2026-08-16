# dictionary is a collection of key-value pairs, where each key is unique and maps to a specific value. Dictionaries are defined using curly braces {} and colons : to separate keys from values.

student = {"name": "Alice", "age": 20, "grade": "A"}
print(student["name"])  # Output: Alice

# example 
phone = {
    "0": "zero",
    "1": "one",
    "2": "two",
    "3": "three",
    "4": "four",
    "5": "five",
    "6": "six",
    "7": "seven",
    "8": "eight",
    "9": "nine"
}

number = input("Enter phone number: ")

for digit in number:
    print(phone[digit], end=" ")