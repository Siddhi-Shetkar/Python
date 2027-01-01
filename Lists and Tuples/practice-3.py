# WAP to ask the user to enter names of their 3 favorite movies and store them in a list 
movie1 = input("Enter the name of your first favorite movie: ")
movie2 = input("Enter the name of your second favorite movie: ")
movie3 = input("Enter the name of your third favorite movie: ")

movies = [movie1, movie2, movie3]
print("Your favorite movies are:", movies)

# WAP to check if a list contains a palindrome of elements
list = [1,2,3]
list1 = list.reverse()
if(list==list1):
    print("The list is a palindrome")
else:
    print("The list is not a palindrome")

# WAP to count the number of students with "A" grade in the following tuple
grades = ("A", "B", "A", "C", "A", "B")
print(grades.count("A"))

# store the above tuple in a list and sort the list 
grades_list = list(grades)
grades_list.sort()
print("Sorted grades list:", grades_list)