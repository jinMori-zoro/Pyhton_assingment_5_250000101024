# Question 40: Write a program to merge the contents of two text files into a third file.

file1 = "file1.txt"
file2 = "file2.txt"
merged_file = "merged.txt"

with open(file1, "w", encoding="utf-8") as f:
    f.write("Part 1: Content from File 1.\n")
with open(file2, "w", encoding="utf-8") as f:
    f.write("Part 2: Content from File 2.\n")

with open(merged_file, "w", encoding="utf-8") as out:
    for fname in [file1, file2]:
        with open(fname, "r", encoding="utf-8") as infile:
            out.write(infile.read())

print(f"Successfully merged '{file1}' and '{file2}' into '{merged_file}'.")
