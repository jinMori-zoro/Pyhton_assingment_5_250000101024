# Question 35: Write a program to search for a specific word in a file and display whether it exists.

filename = "sample.txt"
word_to_find = "learning"

found = False
with open(filename, "r", encoding="utf-8") as f:
    for line in f:
        if word_to_find.lower() in line.lower():
            found = True
            break

if found:
    print(f"The word '{word_to_find}' was FOUND in '{filename}'.")
else:
    print(f"The word '{word_to_find}' was NOT found in '{filename}'.")
