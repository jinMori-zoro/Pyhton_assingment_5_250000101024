# Question 38: Write a program to read a text file and convert all lowercase letters into uppercase letters in another file.

input_file = "sample.txt"
output_file = "uppercase_sample.txt"

with open(input_file, "r", encoding="utf-8") as src, open(output_file, "w", encoding="utf-8") as dst:
    content = src.read()
    dst.write(content.upper())

print(f"Converted content written in uppercase to '{output_file}'.")
