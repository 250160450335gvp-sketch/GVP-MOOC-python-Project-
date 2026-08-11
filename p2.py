# ==========================================
# P2: Student Marks Analysis
# ==========================================

# Store marks of 10 students in a list 
marks_list = [95, 67, 89, 34, 56, 78, 90, 67, 45, 80]
print("Marks List:", marks_list)

# Convert list into tuple
marks_tuple = tuple(marks_list)
print("Marks Tuple:", marks_tuple)

# Store student names and marks
students_dict = {
    "Riya": 95,
    "Priya": 67,
    "Neha": 89,
    "Pooja": 34,
    "Anjali": 56,
    "Kavya": 78,
    "Drashti": 90,
    "Diya": 67,
    "Ishita": 45,
    "Khushi": 80
}

# find highest,lowest and average marks
highest_marks = max(marks_list)
lowest_marks = min(marks_list)
average_marks = sum(marks_list) / len(marks_list)

print("\n--- Analysis Summary ---")
print("Highest Marks:", highest_marks)
print("Lowest Marks :", lowest_marks)
print("Average Marks:", average_marks)

print("\n--- Students Scoring Above Average ---")
for name, marks in students_dict.items():
    if marks > average_marks:
        print(name, ":", marks)

# Remove duplicate marks using sets
unique_marks = set(marks_list)
print("\nUnique Marks (Duplicates Removed):", unique_marks)