# Question 23: Write a program to demonstrate opening a file in append mode (a).

with open("test_append.txt", "a", encoding="utf-8") as f:
    f.write("Appended line in 'a' mode.\n")

print("Data appended in 'a' mode.")
