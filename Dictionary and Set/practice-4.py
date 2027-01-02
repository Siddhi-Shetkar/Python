# WAP to store word meanings in a python dictionary (table and cat)
word_dict = {
    "table": "a piece of furniture with a flat top and one or more legs, providing a level surface on which objects may be placed.",
    "cat": "a small domesticated carnivorous mammal with soft fur, a short snout, and retractable claws. It is widely kept as a pet or for catching mice, and many breeds have been developed."
}

print(word_dict["table"])

# WAP where you are given a list of subjects for students assume 1 classroom is required for each subject. You have to find out how many classrooms are required for the subjects given in the list. Use set to solve this problem.
subjects = ["Math", "Science", "English", "Math", "History", "Science", "Geography"]
unique_subjects = set(subjects) # convert list to set to get unique subjects
print(len(unique_subjects)) # print the number of unique subjects   

# WAP to enter marks of 3 subjects from the user and store them in a dictionary. Start with empty dictionary and add key-value pairs to it. Finally, print the dictionary.
marks = {} # create an empty dictionary
x = int(input("enter phy:"))
marks.update({"phy": x}) # add key-value pair to the dictionary
y = int(input("enter chem:"))
marks.update({"chem": y}) # add key-value pair to the dictionary
z = int(input("enter math:"))
marks.update({"math": z}) # add key-value pair to the dictionary
print(marks)

# wap and figure out a way to store 9 and 9.0 as separate values in the set 
numbers = {9, "9.0"} # 9.0 will be stored as a float and 9 as an integer
print(numbers)

values = {
    ("float", 9.0),
    ("int", 9)
}
print(values) # prints the set containing both values as tuples