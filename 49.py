# Question 49: Write a program to rename a text file and then display its contents.

import os

original_file = "temp_notes.txt"
renamed_file = "final_notes.txt"

with open(original_file, "w", encoding="utf-8") as f:
    f.write("Important Python study notes: Practice makes perfect!")

if os.path.exists(renamed_file):
    os.remove(renamed_file)

os.rename(original_file, renamed_file)

with open(renamed_file, "r", encoding="utf-8") as f:
    print(f"Contents of renamed file '{renamed_file}':")
    print(f.read())
