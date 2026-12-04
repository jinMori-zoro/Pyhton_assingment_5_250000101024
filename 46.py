# Question 46: Write a program to display all filenames present in a specified directory.

import os

directory = "."
print(f"Filenames present in '{os.path.abspath(directory)}':")

for item in os.listdir(directory):
    if os.path.isfile(os.path.join(directory, item)):
        print(f"  [FILE] {item}")
