# Question 10: Write a program to display the contents of a file in reverse order of lines.

filename = "sample.txt"

with open(filename, "r", encoding="utf-8") as f:
    lines = f.readlines()

print("File contents in reverse order of lines:")
for line in reversed(lines):
    print(line.strip())
