# Question 33: Write a program to count the number of digits and special characters in a text file.

filename = "sample.txt"
digits = 0
special = 0

with open(filename, "r", encoding="utf-8") as f:
    for ch in f.read():
        if ch.isdigit():
            digits += 1
        elif not ch.isalpha() and not ch.isspace():
            special += 1

print(f"File: '{filename}'")
print("Digits count:", digits)
print("Special characters count:", special)
