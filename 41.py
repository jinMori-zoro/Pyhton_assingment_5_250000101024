# Question 41: Write a program to check whether a specified file exists using standard file-related functions.

import os

filename = "sample.txt"

if os.path.isfile(filename):
    print(f"File '{filename}' exists.")
else:
    print(f"File '{filename}' does NOT exist.")
