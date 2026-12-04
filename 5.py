# Question 5: Write a program to read all lines of a file using the readlines() function.

filename = "lines.txt"

with open(filename, "r", encoding="utf-8") as f:
    lines = f.readlines()

print("All lines as a list using readlines():")
for idx, line in enumerate(lines, 1):
    print(f"{idx}: {line.strip()}")
