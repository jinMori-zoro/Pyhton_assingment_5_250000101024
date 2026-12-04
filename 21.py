# Question 21: Write a program to demonstrate opening a file in read mode (r).

# Read mode opens for reading; fails if file does not exist
with open("sample.txt", "r", encoding="utf-8") as f:
    data = f.read(50)
    print("Read first 50 chars in 'r' mode:")
    print(data)
