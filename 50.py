# Question 50: Write a program to create a text file, write data into it, read its contents, close it and finally delete it.

import os

filename = "lifecycle_test.txt"

# 1. Create and write data
with open(filename, "w", encoding="utf-8") as f:
    f.write("Temporary data testing complete lifecycle of a file.\n")
print("1. File created and data written.")

# 2. Read contents
with open(filename, "r", encoding="utf-8") as f:
    content = f.read()
    print("2. Read contents:", content.strip())

# 3. File is automatically closed by with-statement context manager
print("3. File closed successfully.")

# 4. Delete the file
os.remove(filename)
print("4. File deleted. Still exists?", os.path.exists(filename))
