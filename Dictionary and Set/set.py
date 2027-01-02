collection = {1,2,2,2,2,3,4}
print(type(collection)) # returns the type of the collection
print(collection) # returns the collection
print(len(collection)) # returns the length of the collection

null_set = set() # creates an empty set

# set methods
null_set.add(5) # adds an element to the set
collection.remove(2) # removes an element from the set
my_set=((1,2,3,4,5)) #tuple in set
my_set.clear() # removes all elements from the set

print(collection.pop()) # removes and returns an arbitrary element from the set

set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
print(set1.union(set2)) # returns a set containing all elements from both sets
print(set1.intersection(set2)) # returns a set containing elements common to both sets