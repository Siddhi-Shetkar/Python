# Write a program that takes your name as input and prints the length of your name.
name = input("Enter your name:")
print("length of your name:", len(name))

# find occurence of $ in a string
str = "Hi im $ and im doing my ma$sters in computer science"
print("Occurrence of $ in the string:", str.count("$"))

# write a program to check a number is odd or even
num = int(input("Enter a number:"))
if(num%2==0):
    print("Even")
else:
    print("Odd")

# find the greatest of three numbers
num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number:"))   
num3 = int(input("Enter third number:"))
if(num1>num2):
    if(num1>num3):
        print(num1, "is the greatest")
    else:
        print(num3, "is the greatest")
else:
    if(num2>num3):
        print(num2, "is the greatest")
    else:
        print(num3, "is the greatest")

n = int(input("Enter a number:"))
if(n%7==0):
    print(n, "is divisible by 7")
else:
    print(n, "is not divisible by 7")