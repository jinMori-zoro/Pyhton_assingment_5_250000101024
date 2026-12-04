# Question 27: Write a program to display the current file pointer position using tell().

filename = "sample.txt"

with open(filename, "r", encoding="utf-8") as f:
    print("Initial position (tell):", f.tell())
    f.read(10)
    print("Position after reading 10 characters:", f.tell())
    f.read(20)
    print("Position after reading 20 more characters:", f.tell())
