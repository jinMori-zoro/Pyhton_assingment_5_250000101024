# Question 19: Write a program to store the multiplication table of a given number in a text file.

num = 5
filename = f"table_{num}.txt"

with open(filename, "w", encoding="utf-8") as f:
    f.write(f"Multiplication Table of {num}:\n")
    for i in range(1, 11):
        f.write(f"{num} x {i:2d} = {num * i}\n")

print(f"Table of {num} stored in '{filename}'.")
