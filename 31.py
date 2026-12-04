# Question 31: Write a program to count the number of vowels in a text file.

filename = "sample.txt"
vowels = "aeiouAEIOU"
vowel_count = 0

with open(filename, "r", encoding="utf-8") as f:
    for char in f.read():
        if char in vowels:
            vowel_count += 1

print(f"Total vowels in '{filename}': {vowel_count}")
