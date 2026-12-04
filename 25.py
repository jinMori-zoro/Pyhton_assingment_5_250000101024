# Question 25: Write a program to demonstrate opening a file in write and read mode (w+).

# 'w+' truncates file (or creates new) then allows reading and writing
with open("test_wplus.txt", "w+", encoding="utf-8") as f:
    f.write("Data written in w+ mode.\n")
    f.seek(0)  # Move pointer back to start to read
    content = f.read()
    print("Read back in w+ mode:", content.strip())
