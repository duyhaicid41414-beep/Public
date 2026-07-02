
number = 25
text = "{} is the number of my books"
print(text.format(number))

my_project = 35
company_project = 160
text = " my company project {1} and my project is {0}"
print(text.format(my_project,  company_project))

teams = [" American", "England", "French", "germani"]
print(teams)
print(teams[1])
print(teams[1:3])

student_name = ([" Talor", "Philip", "Elisabet", "Victor", "Raymont"])
math_score = [9, 7, 8, 6, 4]
student_name.extend(math_score)
print(student_name)

student_name = ["N. Long", "T. Minh", "P. Hung"]
math_score = [5, 6, 7]
math_score.extend(student_name)
print(math_score)







