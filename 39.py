# Question 39: Write a program to read a file and write its contents into another file in reverse character order.

input_file = "sample.txt"
output_file = "reversed_sample.txt"

with open(input_file, "r", encoding="utf-8") as src, open(output_file, "w", encoding="utf-8") as dst:
    content = src.read()
    dst.write(content[::-1])

print(f"Contents reversed and saved to '{output_file}'.")
