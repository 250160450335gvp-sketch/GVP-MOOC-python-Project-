
# Student Information System

# ----- Input Section --------
roll_no = int(input("Enter Roll No: "))
name = input("Enter Name: ")
age = int(input("Enter Age: "))

# Input marks for four subjects
marks1 = int(input("Enter marks of Subject 1: "))
marks2 = int(input("Enter marks of Subject 2: "))
marks3 = int(input("Enter marks of Subject 3: "))
marks4 = int(input("Enter marks of Subject 4: "))

# Calculate total and percentage
total = marks1 + marks2 + marks3 + marks4
percentage = total / 4

# check pass or fail
passed = (marks1 >= 40) and (marks2 >= 40) and (marks3 >= 40) and (marks4 >= 40)

#display the result
print("\n+----------------+----------------+")
print("------ Personal Details ------")
print("| Roll No        | " + str(roll_no))
print("| Name           | " + name)
print("| Age            | " + str(age))

print("--------------------------------")
print("------ Subject & Marks ------")
print("| Subject 1      | " + str(marks1))
print("| Subject 2      | " + str(marks2))
print("| Subject 3      | " + str(marks3))
print("| Subject 4      | " + str(marks4))

print("--------------------------------")
print("------ Result Details ------")
print("| Total Marks    | " + str(total))
print("| Percentage     | {:.2f}%".format(percentage))
print("+----------------+----------------+")

# Final Result
if passed:
    print("Result       : PASS")
else:
    print("Result       : FAIL")
print("Note: Minimum 40 marks are required in each subject.")
