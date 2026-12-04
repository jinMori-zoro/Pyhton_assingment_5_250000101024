# Question 36: Write a program to find the longest word in a text file.

filename = "sample.txt"

with open(filename, "r", encoding="utf-8") as f:
    words = f.read().split()

if words:
    longest = max(words, key=len)
    print(f"Longest word in '{filename}' is '{longest}' (length: {len(longest)}).")
else:
    print("File is empty.")
