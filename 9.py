# Question 9: Write a program to display only those lines of a file that contain a particular word.

filename = "sample.txt"
search_word = "Python"

print(f"Lines containing the word '{search_word}':")
with open(filename, "r", encoding="utf-8") as f:
    for line_num, line in enumerate(f, 1):
        if search_word.lower() in line.lower():
            print(f"Line {line_num}: {line.strip()}")
