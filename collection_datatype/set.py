# sets order is not maintained and it does not allow duplicate values
subjects = {"Math", "Science", "English", "History",}
art_subjects = {"Art", "Science", "Dance", "History",}

#intersection method is used to find the common elements between two sets
common_subjects = subjects.intersection(art_subjects)
print(common_subjects)  # Output: {'Science', 'History'}

# difference method is used to find the elements that are present in one set but not in the other
unique_subjects = subjects.difference(art_subjects)
print(unique_subjects)  # Output: {'Math', 'English'}

# union method is used to combine the elements of two sets, removing duplicates
all_subjects = subjects.union(art_subjects)
print(all_subjects)  # Output: {'Math', 'Science', 'English', 'History', 'Art', 'Dance'}

# Empty set
empty_set = set()
empty_set = {} # this is not an empty set, it is an empty dictionary. To create an empty set, you need to use the set() constructor.
