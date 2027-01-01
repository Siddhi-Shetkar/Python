# Conditional statements are used to perform different actions based on different conditions.

age = 21
if(age<18):
    print("You are a minor")
elif(age>=18 and age<60):
    print("You are an adult")
else:
    print("You are a senior citizen")


num = 5
if(num>0):
    print("The number is positive") #indentation is important in python
else:
    print("The number is negative")

marks = 85
if(marks>=90):  
    print("Grade A")
elif(marks>=80 and marks<90):
    print("Grade B")
else:
    print("Grade C")

# nesting is an if statement inside another if statement
if(age>=18):
    if(age>=18 and age<60):
        print("You are an adult")
    else:
        print("You are a senior citizen")


