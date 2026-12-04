# Question 6: Write a program to count the total number of characters in a text file.

filename = "sample.txt"

with open(filename, "r", encoding="utf-8") as f:
    content = f.read()
    char_count = len(content)

print(f"Total number of characters in '{filename}': {char_count}")
