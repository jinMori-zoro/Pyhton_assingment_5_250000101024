# Question 11: Write a program to create a new text file and write a welcome message into it.

new_file = "welcome.txt"

with open(new_file, "w", encoding="utf-8") as f:
    f.write("Welcome to the World of Python Programming!\nEnjoy learning!")

print(f"Successfully created '{new_file}' with welcome message.")
