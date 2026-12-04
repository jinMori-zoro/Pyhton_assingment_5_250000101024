# Question 16: Write a program to demonstrate the difference between write mode and append mode.

# Write mode ('w') overwrites existing content
with open("mode_demo.txt", "w", encoding="utf-8") as f:
    f.write("Initial content written with 'w' mode.\n")

# Append mode ('a') preserves existing content and adds at the end
with open("mode_demo.txt", "a", encoding="utf-8") as f:
    f.write("Additional content added with 'a' mode.\n")

with open("mode_demo.txt", "r", encoding="utf-8") as f:
    print("Contents of mode_demo.txt:")
    print(f.read())
