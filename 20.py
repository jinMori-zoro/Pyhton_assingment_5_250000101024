# Question 20: Write a program to store the first 100 natural numbers in a text file.

filename = "first_100_numbers.txt"

with open(filename, "w", encoding="utf-8") as f:
    for i in range(1, 101):
        f.write(f"{i}\n")

print(f"First 100 natural numbers saved to '{filename}'.")
