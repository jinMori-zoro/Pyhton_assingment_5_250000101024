# Question 3: Write a program to read only the first 10 characters from a file.

filename = "sample.txt"

with open(filename, "w", encoding="utf-8") as f:
    f.write("Uttarakhand Technical University, Dehradun")

with open(filename, "r", encoding="utf-8") as f:
    first_10 = f.read(10)

print(f"First 10 characters: '{first_10}'")
