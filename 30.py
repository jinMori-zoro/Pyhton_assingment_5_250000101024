# Question 30: Write a program to demonstrate the use of close() and check whether a file is closed.

f = open("sample.txt", "r", encoding="utf-8")
print("Before close(): Is file closed?", f.closed)
f.close()
print("After close() : Is file closed?", f.closed)
