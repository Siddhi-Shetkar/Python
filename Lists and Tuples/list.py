# list is a collection which is ordered and changeable. Allows duplicate members.
marks = [85, 92, 76, 88, 95]
print("Marks:", marks)
print(type(marks))
print(marks[0])
print(len(marks))

student = ["Siddhi", 20, "Information Technology", "Hyderabad"]
print("Student:", student)
print(type(student))
print(student[0])
student[3] = "Kondapur"
print("Updated Student:", student) 

# list slicing
print(student[1:4]) # prints elements from index 1 to 3
print(student[:3]) # prints elements from index 0 to 2
print(student[2:]) # prints elements from index 2 to the end

# negative slicing
print(student[-3:-1]) # prints elements from index -3 to -2

# list methods
list = [2,1,3]
list.append(4) # adds 4 to the end of the list
print("List after append:", list)
list.sort() # sorts the list in ascending order
print("List after sort:", list)
list.reverse() # reverses the list
print("List after reverse:", list)
list.insert(1, 5) # inserts 5 at index 1
print("List after insert:", list) 
list.sort(reverse=True) # sorts the list in descending order
print("List after sort in descending order:", list)
list.remove(3) # removes the first occurrence of 3 from the list
list.pop() # removes the last element from the list
print("List after remove and pop:", list)