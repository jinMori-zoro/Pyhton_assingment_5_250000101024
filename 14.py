# Question 14: Write a program to accept text from the user and store it in a file.

filename = "user_input.txt"
user_text = "This is sample input text stored programmatically."

with open(filename, "w", encoding="utf-8") as f:
    f.write(user_text)

print(f"Text stored in '{filename}': {user_text}")
