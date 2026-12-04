# Question 47: Write a program to check whether a specified path represents a file or directory.

import os

paths_to_check = ["sample.txt", "test_directory", "non_existent_path"]

for path in paths_to_check:
    if os.path.isdir(path):
        print(f"'{path}' is a Directory.")
    elif os.path.isfile(path):
        print(f"'{path}' is a File.")
    else:
        print(f"'{path}' does not exist or is unknown.")
