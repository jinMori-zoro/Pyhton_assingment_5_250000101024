# Question 22: Write a program to demonstrate opening a file in write mode (w).

# Write mode creates a new file or overwrites an existing file
with open("test_write.txt", "w", encoding="utf-8") as f:
    f.write("Written in 'w' mode. Overwrites if file existed.\n")

print("File successfully created and written in 'w' mode.")
