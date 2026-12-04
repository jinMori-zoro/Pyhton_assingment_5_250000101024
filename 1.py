# Question 1: Write a Python program to open an existing text file in read mode and display its contents.

filename = "sample.txt"

# Creating sample file if it does not exist
with open(filename, "w", encoding="utf-8") as f:
    f.write("Hello! This is a test file for Python file handling.\nLearning Python is fun!")

# Opening in read mode
with open(filename, "r", encoding="utf-8") as file:
    content = file.read()
    print("Contents of file:")
    print(content)
