# Question 29: Write a program to read a file from a specified file pointer position.

filename = "sample.txt"
offset = 12

with open(filename, "r", encoding="utf-8") as f:
    f.seek(offset)
    remaining_text = f.read()

print(f"Reading from offset {offset}:")
print(remaining_text)
