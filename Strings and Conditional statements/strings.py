# string and its operations
str1 = "This is a sample string. \n It can span multiple lines."
str2 = 'Apnacollege'
str3 = """This is a multi-line string."""
print(str1)
# concatination of strings
print(str2+" " + str3)
# length of string
l = len(str1)
print(l)
print(str2[0])
# positive slicing
print(str2[1:4])
print(str2[:4])
print(str2[1:]) 

# negative slicing
str = "apple"
print(str[-3:-1]) # prints 'pl'

# string functions
# checks if the string ends with the specified suffix
print(str1.endswith("lines.")) 

print(str.capitalize()) # capitalizes the first letter of the string

# replace
print(str2.replace("college", "university")) # replaces 'college' with 'university'

print(str3.find("multi")) # returns the index of the first occurrence of 'multi'

print(str3.find("apna")) # returns -1 if the substring is not found

# count 
print(str2.count("a")) # counts the number of occurrences of 'a' in str2

