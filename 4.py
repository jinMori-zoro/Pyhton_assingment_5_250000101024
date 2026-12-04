# Question 4: Write a program to read a file line by line using the readline() function.

filename = "lines.txt"

with open(filename, "w", encoding="utf-8") as f:
    f.write("First line\nSecond line\nThird line\n")

with open(filename, "r", encoding="utf-8") as f:
    line = f.readline()
    line_num = 1
    while line:
        print(f"Line {line_num}: {line.strip()}")
        line = f.readline()
        line_num += 1
