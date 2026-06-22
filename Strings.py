# a = 'python's is a good language ' # this will give an error because of the single quote in the string
a = "python's is a good language" # this will work because we are using double quotes to define the string

b = '''this is a multi line string
it can contain single and double quotes without any error
it is also used for docstrings
''' 
# this is also a string but it can be used for multi line string and it can also contain single and double quotes without any error

# indexing
test = "python"
print(test[0]) # this will print the first character of the string which is 'p' , positive indexing starts from 0
print(test[-1]) # this will print the last character of the string which is 'n' # negative indexing starts from 1 
print(test[0:3]) # this will print the characters from index 0 to 2 which is 'pyt' , the end index is exclusive
print(test[:3]) # this will print the characters from index 0 to 2 which is 'pyt' , if we don't specify the start index it will start from 0
print(test[3:9]) # this will print the characters from index 3 to 5 which is 'hon' , the end index is exclusive
print(test[3:]) # this will print the characters from index 3 to the end of the string which is 'hon' , if we don't specify the end index it will go till the end of the string
print(test[:]) # this will print the whole string which is 'python' , if we don't specify the start and end index it will print the whole string
print(test[1:-1]) # this will print the characters from index 1 to the second last character which is 'ytho' , the end index is exclusive

# formaatting strings
first_name = " Jaismeen"
last_name= "Kaur"
message = f"{first_name} {last_name} is great" # The f in front of a string means formatted string literal (usually called an f-string).
#It lets you put variables directly inside a string using {}.
print(message) # this will print the formatted message

# String methods
name = "Jaismeen Kaur"
print(len(name)) #this will print the length of the string which is 13
print(name.upper()) # this will print the string in uppercase which is 'JAISMEEN KAUR'
print(name.lower()) # this will print the string in lowercase which is 'jaismeen kaur'
print(name.find('Kaur')) # this will print the index of the first occurrence of the substring 'Kaur' which is 9
print(name.replace('Kaur', 'Singh')) # this will replace the substring 'Kaur' with 'Singh' and print the new string which is 'Jaismeen Singh' it is case sensitive if we try to replace 'kaur' with 'Singh' it will not work because of the case sensitivity
print(name.split()) # this will split the string into a list of words which is ['Jaismeen', 'Kaur'] by default it splits by space but we can also specify the separator like name.split('a') which will split the string by 'a' and give us ['J', 'ismeen K', 'ur']
print(name.strip()) # this will remove the leading and trailing whitespace from the string which is 'Jaismeen Kaur' in this case there is no leading or trailing whitespace so it will print the same string
print(name.title()) # this will convert the first character of each word to uppercase and the rest to lowercase which is 'Jaismeen Kaur' in this case it will print the same string because the first character of each word is already uppercase and the rest are lowercase



