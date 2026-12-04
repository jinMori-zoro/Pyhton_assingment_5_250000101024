# Question 8: Write a program to count the total number of words in a text file.

filename = "sample.txt"

with open(filename, "r", encoding="utf-8") as f:
    content = f.read()
    words = content.split()
    word_count = len(words)

print(f"Total word count in '{filename}': {word_count}")
