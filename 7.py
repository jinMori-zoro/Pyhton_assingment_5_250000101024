# Question 7: Write a program to count the total number of lines in a text file.

filename = "sample.txt"

with open(filename, "r", encoding="utf-8") as f:
    lines = f.readlines()
    line_count = len(lines)

print(f"Total lines in '{filename}': {line_count}")
