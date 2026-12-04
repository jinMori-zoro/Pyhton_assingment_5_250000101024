# Question 12: Write a program to write five student names into a text file.

filename = "students.txt"
students = ["Alice", "Bob", "Charlie", "David", "Emma"]

with open(filename, "w", encoding="utf-8") as f:
    for name in students:
        f.write(name + "\n")

print(f"Successfully wrote {len(students)} student names to '{filename}'.")
