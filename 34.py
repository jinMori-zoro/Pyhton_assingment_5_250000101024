# Question 34: Write a program to count the occurrences of a particular word in a text file.

filename = "sample.txt"
target_word = "python"
count = 0

with open(filename, "r", encoding="utf-8") as f:
    for line in f:
        words = line.lower().split()
        count += words.count(target_word.lower())

print(f"The word '{target_word}' appears {count} times in '{filename}'.")
