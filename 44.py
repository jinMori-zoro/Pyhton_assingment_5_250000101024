# Question 44: Write a program to delete an existing file using the os module.

import os

temp_file = "delete_me.txt"

with open(temp_file, "w", encoding="utf-8") as f:
    f.write("Temporary file to be deleted.")

print("Created:", temp_file)
os.remove(temp_file)
print("Deleted:", temp_file, "Exists?", os.path.exists(temp_file))
