# Question 43: Write a program to rename an existing file using the os module.

import os

old_name = "to_rename.txt"
new_name = "renamed_file.txt"

with open(old_name, "w", encoding="utf-8") as f:
    f.write("Temporary file for renaming test.")

if os.path.exists(new_name):
    os.remove(new_name)

os.rename(old_name, new_name)
print(f"Renamed '{old_name}' to '{new_name}'.")
