# Question 24: Write a program to demonstrate opening a file in read and write mode (r+).

# 'r+' allows both reading and writing; file pointer begins at start
filename = "read_write.txt"
with open(filename, "w", encoding="utf-8") as f:
    f.write("AAAABBBBCCCC")

with open(filename, "r+", encoding="utf-8") as f:
    content = f.read()
    print("Original content in r+:", content)
    f.seek(0)
    f.write("ZZZZ")  # Overwrite first 4 characters

with open(filename, "r", encoding="utf-8") as f:
    print("Modified content after r+ write:", f.read())
