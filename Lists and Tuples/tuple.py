# tuple means immutable list, once created it cannot be modified
marks = (85, 92, 76, 88, 95)
print("Marks:", marks)
print(type(marks))
print(marks[0])
print(len(marks))

tup = (1,) # tuple with single element, comma is necessary
print("Tuple:", tup)
print(type(tup))

# slicing 
print(marks[1:4]) # prints elements from index 1 to 3

# tuple methods
print(marks.index(88)) # returns the index of the first occurrence of 88

print(marks.count(92)) # counts the number of occurrences of 92 in marks