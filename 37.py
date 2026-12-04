# Question 37: Write a program to read a file and display only those lines that start with a particular character.

filename = "sample.txt"
start_char = 'H'

print(f"Lines starting with '{start_char}':")
with open(filename, "r", encoding="utf-8") as f:
    for line in f:
        if line.startswith(start_char):
            print(line.strip())
