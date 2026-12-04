# Question 17: Write a program to copy the contents of one text file into another file.

source = "source.txt"
destination = "destination.txt"

with open(source, "w", encoding="utf-8") as f:
    f.write("Important data to be copied across files.\n")

with open(source, "r", encoding="utf-8") as src, open(destination, "w", encoding="utf-8") as dst:
    for line in src:
        dst.write(line)

print(f"Successfully copied from '{source}' to '{destination}'.")
