# Question 26: Write a program to demonstrate opening a file in append and read mode (a+).

# 'a+' allows reading and appending; file pointer starts at end for writes
with open("test_aplus.txt", "a+", encoding="utf-8") as f:
    f.write("New line appended with a+.\n")
    f.seek(0)  # Move pointer to beginning to read
    data = f.read()
    print("All content read via a+:")
    print(data.strip())
