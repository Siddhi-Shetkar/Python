# dictionary is a collection of key-value pairs. It is unordered, mutable, and indexed. In Python, dictionaries are written with curly brackets, and they have keys and values.
# key can be of any data type, but they must be unique and immutable. Values can be of any data type and can be duplicated.
dict = {
    "name": "Siddhi", 
    "CGPA": 8.96,
    "Branch": "Information Technology",
    "Subjects": ["Python", "Java", "C++"],
    "Topics" : ("Dictionary", "Set")
}
print(dict)
print(dict["name"]) # accessing value using key
dict["name"] = "Siddhi Shetkar" # updating value using key
print(dict)

# nested dictionary is a dictionary inside a dictionary. It is used to store complex data structures. In Python, nested dictionaries are written with curly brackets, and they have keys and values.
student = {
    "name": "Siddhi", 
    "subjects":{
        "Python": {
            "marks": 95,
            "grade": "A"
        },
        "Java": {
            "marks": 90,
            "grade": "A"
        },
        "C++": {
            "marks": 85,
            "grade": "B"
        }
    }
}
print(student["subjects"]["Python"]["marks"]) # accessing value using key

# dictionary methods
print(dict.keys()) # returns a list of keys in the dictionary

print(dict.values()) # returns a list of values in the dictionary

print(list(dict.keys())) # returns a list of keys in the dictionary

print(dict.items()) # returns a list of tuples containing key-value pairs in the dictionary

print(dict.get("name")) # returns the value of the specified key

print(dict.update({"name": "Siddhi Shetkar"})) # updates the value of the specified key 