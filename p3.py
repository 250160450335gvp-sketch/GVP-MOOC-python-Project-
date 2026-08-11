# ==========================================
# W2-P3: Student Performance Analytics System
# ==========================================

# Subjects list (Tuple)
subjects = ("Python", "DBMS", "BigData", "CyberSecurity", "Cloud Computing")

# Student names (List of 10 Girls)
student_names = [
    "Riya", "Priya", "Neha", "Pooja", "Anjali",
    "Kavya", "Drashti", "Diya", "Ishita", "Khushi"
]

# Duplicate check
duplicate_names = []
for name in student_names:
    if student_names.count(name) > 1 and name not in duplicate_names:
        duplicate_names.append(name)

# Roll numbers starting from 201 using range(201, 211)
roll_numbers = list(range(201, 211))

# Marks in 5 subjects for 10 students
marks_data = [
    [95, 88, 92, 90, 89],
    [67, 72, 65, 70, 68],
    [89, 85, 90, 87, 88],
    [34, 45, 50, 38, 42],
    [56, 60, 58, 62, 59],
    [78, 80, 82, 75, 79],
    [90, 92, 88, 91, 94],
    [67, 70, 68, 65, 69],
    [45, 50, 52, 48, 46],
    [80, 82, 85, 81, 83]
]

# Calculations
total_marks_list = []
percentage_list = []
failed_students = []

for i in range(10):
    total = sum(marks_data[i])
    per = total / 5
    total_marks_list.append(total)
    percentage_list.append(per)
    
    for mark in marks_data[i]:
        if mark < 40:
            if student_names[i] not in failed_students:
                failed_students.append(student_names[i])

# Class Average Percentage
class_avg_per = sum(percentage_list) / 10

# Grade Assigning & Dictionary 
grade_dict = {"A": [], "B": [], "C": [], "D": [], "F": []}

for i in range(10):
    per = percentage_list[i]
    name = student_names[i]
    
    if per >= 85:
        grade = "A"
    elif per >= 75:
        grade = "B"
    elif per >= 65:
        grade = "C"
    elif per >= 50:
        grade = "D"
    else:
        grade = "F"
        
    grade_dict[grade].append(name)

# Highest Scorer and Lowest Scorer
max_total = max(total_marks_list)
min_total = min(total_marks_list)

highest_scorer = student_names[total_marks_list.index(max_total)]
lowest_scorer = student_names[total_marks_list.index(min_total)]

# Second Highest Scorer (without sorting dataset)
temp_totals = list(total_marks_list)
temp_totals.remove(max_total)
second_max_total = max(temp_totals)
second_highest_scorer = student_names[total_marks_list.index(second_max_total)]

# Students scoring above class average
above_avg_students = []
for i in range(10):
    if percentage_list[i] > class_avg_per:
        above_avg_students.append(student_names[i])

# Subject with highest average marks
subject_sums = [0, 0, 0, 0, 0]
for i in range(10):
    for j in range(5):
        subject_sums[j] += marks_data[i][j]

subject_averages = [s_sum / 10 for s_sum in subject_sums]
highest_sub_index = subject_averages.index(max(subject_averages))
highest_avg_subject = subjects[highest_sub_index]

# Sorted names in alphabetical order without modifying original
alphabetical_names = sorted(student_names)

# Display Result
print("=== Student Performance Analytics ===")
print("Class Average Percentage :", round(class_avg_per, 2), "%")
print("Highest Scorer           :", highest_scorer, "(", max_total, "Marks )")
print("Second Highest Scorer    :", second_highest_scorer, "(", second_max_total, "Marks )")
print("Lowest Scorer            :", lowest_scorer, "(", min_total, "Marks )")
print("Subject Highest Average  :", highest_avg_subject)
print("\nStudents Above Average   :", above_avg_students)
print("Failed Students          :", failed_students)
print("Duplicate Student Names  :", duplicate_names if duplicate_names else "None")
print("\nAlphabetical Order       :", alphabetical_names)

print("\n--- Grade Wise Student List ---")
for grade, students_list in grade_dict.items():
    print("Grade", grade, ":", students_list)