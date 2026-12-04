# Question 28: Write a program to change the file pointer position using seek().

filename = "sample.txt"

with open(filename, "r", encoding="utf-8") as f:
    f.seek(5)  # Move to 5th byte
    print("Pointer moved to index 5.")
    print("Next 15 characters:", f.read(15))
