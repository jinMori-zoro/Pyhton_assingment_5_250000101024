# Question 18: Write a program to write student details such as name, roll number and marks into a file.

filename = "student_records.txt"
records = [
    ("Alice", 101, 88.5),
    ("Bob", 102, 92.0),
    ("Charlie", 103, 79.5)
]

with open(filename, "w", encoding="utf-8") as f:
    f.write(f"{'Name':<15}{'Roll No':<10}{'Marks':<10}\n")
    f.write("-" * 35 + "\n")
    for name, roll, marks in records:
        f.write(f"{name:<15}{roll:<10}{marks:<10.1f}\n")

print(f"Student records written to '{filename}'.")
