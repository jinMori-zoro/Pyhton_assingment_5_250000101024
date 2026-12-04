# Question 2: Write a program to read the entire contents of a file using the read() function.

filename = "sample.txt"

with open(filename, "w", encoding="utf-8") as f:
    f.write("Line 1: Python programming.\nLine 2: Data Structures and Algorithms.")

with open(filename, "r", encoding="utf-8") as f:
    full_content = f.read()

print("Full file content using read():")
print(full_content)
