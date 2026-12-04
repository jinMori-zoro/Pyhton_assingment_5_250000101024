# Question 32: Write a program to count the number of uppercase and lowercase letters in a file.

filename = "sample.txt"
upper_count = 0
lower_count = 0

with open(filename, "r", encoding="utf-8") as f:
    for ch in f.read():
        if ch.isupper():
            upper_count += 1
        elif ch.islower():
            lower_count += 1

print(f"File: '{filename}'")
print("Uppercase letters:", upper_count)
print("Lowercase letters:", lower_count)
