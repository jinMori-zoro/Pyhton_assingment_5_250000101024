# Question 15: Write a program to append additional text to an existing file.

filename = "sample.txt"

with open(filename, "a", encoding="utf-8") as f:
    f.write("\n[Appended Text]: File handling in Python is simple and clean.")

print(f"Text successfully appended to '{filename}'.")
