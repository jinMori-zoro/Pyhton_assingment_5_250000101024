# Question 45: Write a program to create a new directory using the os module.

import os

new_dir = "test_directory"

if not os.path.exists(new_dir):
    os.mkdir(new_dir)
    print(f"Directory '{new_dir}' created successfully.")
else:
    print(f"Directory '{new_dir}' already exists.")
