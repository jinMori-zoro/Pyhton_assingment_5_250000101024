# Question 13: Write a program to write multiple lines into a file using the writelines() function.

filename = "multi_lines.txt"
lines_to_write = [
    "First line written with writelines().\n",
    "Second line written with writelines().\n",
    "Third line written with writelines().\n"
]

with open(filename, "w", encoding="utf-8") as f:
    f.writelines(lines_to_write)

print("Multiple lines successfully written using writelines().")
